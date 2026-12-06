#!/usr/bin/env node
// Full-page screenshots of a local HTML file at desktop and phone widths.
//
//   node evals/skills-judged/render.mjs <index.html> <out-dir> [browser-executable]
//
// Drives a Chromium-based browser over the DevTools protocol so that viewport
// units keep their real meaning (a tall window would stretch 100vh sections).
// Needs Node 22+ (built-in WebSocket) and Edge or Chrome.

import { spawn } from "node:child_process";
import { existsSync, mkdirSync, mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const VIEWPORTS = [
  { name: "desktop", width: 1440, height: 900, mobile: false, scale: 1 },
  { name: "mobile", width: 390, height: 844, mobile: true, scale: 2 },
];
const MAX_HEIGHT = 9000; // keep images readable for a reviewer

const CANDIDATES = [
  process.env.BROWSER_PATH,
  "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
  "C:/Program Files/Google/Chrome/Application/chrome.exe",
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
  "/usr/bin/google-chrome",
  "/usr/bin/chromium",
  "/usr/bin/chromium-browser",
].filter(Boolean);

const [htmlArg, outArg, browserArg] = process.argv.slice(2);
if (!htmlArg || !outArg) {
  console.error("usage: render.mjs <index.html> <out-dir> [browser-executable]");
  process.exit(2);
}
const browser = browserArg || CANDIDATES.find((path) => existsSync(path));
if (!browser) {
  console.error("no Chromium-based browser found; pass its path or set BROWSER_PATH");
  process.exit(2);
}

const html = resolve(htmlArg);
const outDir = resolve(outArg);
mkdirSync(outDir, { recursive: true });
const profile = mkdtempSync(join(tmpdir(), "agentit-render-"));
const child = spawn(browser, [
  "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
  "--remote-debugging-port=0", `--user-data-dir=${profile}`, "about:blank",
], { stdio: ["ignore", "ignore", "pipe"] });

const endpoint = await new Promise((done, fail) => {
  let buffer = "";
  const timer = setTimeout(() => fail(new Error("browser did not expose DevTools")), 20000);
  child.stderr.on("data", (chunk) => {
    buffer += chunk;
    const match = buffer.match(/DevTools listening on (ws:\/\/\S+)/);
    if (match) { clearTimeout(timer); done(match[1]); }
  });
  child.on("exit", () => fail(new Error("browser exited early")));
});

const socket = new WebSocket(endpoint);
await new Promise((done, fail) => { socket.onopen = done; socket.onerror = fail; });
let nextId = 0;
const pending = new Map();
const waiters = [];
socket.onmessage = (event) => {
  const message = JSON.parse(event.data);
  if (message.id && pending.has(message.id)) {
    const { done, fail } = pending.get(message.id);
    pending.delete(message.id);
    message.error ? fail(new Error(message.error.message)) : done(message.result);
  } else if (message.method) {
    for (const waiter of [...waiters]) {
      if (waiter.method === message.method && waiter.sessionId === message.sessionId) {
        waiters.splice(waiters.indexOf(waiter), 1);
        waiter.done(message.params);
      }
    }
  }
};
const send = (method, params = {}, sessionId) => new Promise((done, fail) => {
  const id = ++nextId;
  pending.set(id, { done, fail });
  socket.send(JSON.stringify({ id, method, params, sessionId }));
});
const once = (method, sessionId, ms = 15000) => new Promise((done) => {
  const waiter = { method, sessionId, done };
  waiters.push(waiter);
  setTimeout(() => { if (waiters.includes(waiter)) { waiters.splice(waiters.indexOf(waiter), 1); done(null); } }, ms);
});
const sleep = (ms) => new Promise((done) => setTimeout(done, ms));

try {
  for (const view of VIEWPORTS) {
    const { targetId } = await send("Target.createTarget", { url: "about:blank" });
    const { sessionId } = await send("Target.attachToTarget", { targetId, flatten: true });
    await send("Page.enable", {}, sessionId);
    await send("Emulation.setDeviceMetricsOverride", {
      width: view.width, height: view.height, deviceScaleFactor: view.scale, mobile: view.mobile,
    }, sessionId);
    const loaded = once("Page.loadEventFired", sessionId);
    await send("Page.navigate", { url: pathToFileURL(html).href }, sessionId);
    await loaded;
    await sleep(1500); // web fonts and entrance animations
    // Reveal scroll-triggered content, then return to the top. Jumps are
    // instant: with `scroll-behavior: smooth` an animated scroll never arrives,
    // so reveal observers would not fire and the first-screen shot would start
    // mid-page.
    await send("Runtime.evaluate", { awaitPromise: true, expression: `(async () => {
      const step = Math.round(window.innerHeight * 0.6);
      const wait = (ms) => new Promise((r) => setTimeout(r, ms));
      for (let y = 0; y < document.documentElement.scrollHeight; y += step) {
        window.scrollTo({ top: y, left: 0, behavior: "instant" }); await wait(200);
      }
      window.scrollTo({ top: document.documentElement.scrollHeight, left: 0, behavior: "instant" }); await wait(300);
      window.scrollTo({ top: 0, left: 0, behavior: "instant" }); await wait(1200);
      return window.scrollY;
    })()` }, sessionId);
    const { cssContentSize } = await send("Page.getLayoutMetrics", {}, sessionId);
    const height = Math.min(Math.ceil(cssContentSize.height), MAX_HEIGHT);
    const overflow = Math.ceil(cssContentSize.width) > view.width;
    const fold = await send("Page.captureScreenshot", { format: "png" }, sessionId);
    writeFileSync(join(outDir, `${view.name}-fold.png`), Buffer.from(fold.data, "base64"));
    const full = await send("Page.captureScreenshot", {
      format: "png", captureBeyondViewport: true,
      clip: { x: 0, y: 0, width: view.width, height, scale: view.mobile ? 1 : 0.75 },
    }, sessionId);
    writeFileSync(join(outDir, `${view.name}-full.png`), Buffer.from(full.data, "base64"));
    console.log(`${view.name}: ${view.width}x${Math.ceil(cssContentSize.height)} css px${overflow ? " (horizontal overflow)" : ""}`);
    await send("Target.closeTarget", { targetId });
  }
} finally {
  socket.close();
  child.kill();
  await sleep(300);
  try { rmSync(profile, { recursive: true, force: true }); } catch { /* browser may still hold files */ }
}
