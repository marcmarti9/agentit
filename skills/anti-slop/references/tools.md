# Tools for each kind of work

A bold idea often needs more than HTML. Choose the idea first, then the tool that makes it real: a restaurant needs photos of its food, a tide needs its data, a clip needs a timeline. Nothing here is compulsory, and a small job needs none of it.

**Photos before 3D.** To show a real thing, look for a photo: how and where is in [interface.md](interface.md) (S11). 3D is for what no photo can show, and it stays only if it passes for real. If the idea is a figure, a sentence, an order or a movement, a model only makes the page heavier. When the last few pieces were 3D, look first for one that is not.

## Before installing

1. Run `antislop.py tools`. It says which of these are here already and how to get the others.
2. Prefer what the project or the computer already has. A tool the user pays for, such as Figma, Photoshop or an image model, comes before a free one that does the same.
3. If a missing one would make the result clearly better, ask once, for all of them together: what each is for, where it comes from and how much room it takes. Install only after a yes, unless the user has already said that installing is fine. On a computer that is not theirs, or if the answer is no, go on with the last column.
4. Install with the system's package manager or from the author's own site, never from a copy. For a library, add it to the project only if the page needs it when it runs.
5. Never create an account, start a trial or spend money without asking. Read the licence before using something in a product that is sold.
6. Run everything without opening windows, and keep what you made it with (the script, the scene, the prompt) so that it can be changed later.

## Programs

| Kind of work | Tool | What it is for | Command | Windows | macOS | Linux | Without it |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3D, when no photo can do it | Blender | Render an object that turns or a place that changes, with real light. Run it with `blender -b -P script.py` | `blender` | `winget install -e --id BlenderFoundation.Blender` | `brew install --cask blender` | `snap install blender --classic` | A real photo with its licence, a generated picture, or an honest gap (S11) |
| Pictures and 3D | ImageMagick | Crop, resize, convert and compare pictures | `magick` | `winget install -e --id ImageMagick.ImageMagick` | `brew install imagemagick` | `apt install imagemagick` | Pillow, in Python |
| Icons and logos | Inkscape | Clean, join and export vectors | `inkscape` | `winget install -e --id Inkscape.Inkscape` | `brew install --cask inkscape` | `apt install inkscape` | The project's icon set as it comes |
| Motion and video | FFmpeg | Cut, join and compress video, and take the frames of an animation to look at them | `ffmpeg` | `winget install -e --id Gyan.FFmpeg` | `brew install ffmpeg` | `apt install ffmpeg` | Captures from the browser |
| Screens and checks | Chrome | Draw the page at every size and look at it | `chrome` | `winget install -e --id Google.Chrome` | `brew install --cask google-chrome` | `apt install chromium` | Edge or any Chromium |
| Screens and checks | Node.js | Run Playwright, axe and the libraries below | `node` | `winget install -e --id OpenJS.NodeJS.LTS` | `brew install node` | `apt install nodejs npm` | Plain HTML, CSS and JavaScript |
| Charts and diagrams | D2 | Diagrams from text, laid out for you | `d2` | `winget install -e --id Terrastruct.D2` | `brew install d2` | See d2lang.com | SVG by hand, on a grid |
| Charts and diagrams | Graphviz | Graphs with many nodes and links | `dot` | `winget install -e --id Graphviz.Graphviz` | `brew install graphviz` | `apt install graphviz` | Fewer nodes, which is often better |
| Copy | Vale | Check a text against the project's own style and words | `vale` | `winget install -e --id errata-ai.Vale` | `brew install vale` | See vale.sh | `antislop.py check text.md` and reading aloud |
| Documents and slides | Typst | PDFs with careful type, from text | `typst` | `winget install -e --id Typst.Typst` | `brew install typst` | See typst.app | HTML printed to PDF from Chrome |

## Libraries and packages

These go into one project, or run once with `npx`. Licences change: read them on the day.

| Kind of work | Use | Licence |
| --- | --- | --- |
| Screens and checks | Playwright: real clicks, phones, several browsers. `@axe-core/cli`: accessibility faults. Lighthouse: weight and speed | Apache-2.0, MPL-2.0, Apache-2.0 |
| Pictures and 3D | three.js for a model people turn or walk through, when a picture is not enough. `@gltf-transform/cli` to make models lighter | MIT, MIT |
| Photos | Openverse and Wikimedia Commons, searched without an account; Unsplash and Pexels | One per photo: read it, keep it with the file |
| Icons and logos | Lucide or Phosphor, one of them. Simple Icons for brands. SVGO to clean files | ISC, MIT, CC0-1.0 (the logos stay their owners' trademarks), MIT |
| Motion and video | CSS first. Motion for React and springs, GSAP for long sequences, Rive or Lottie for pieces drawn by an animator, Remotion for video made with code | MIT, GSAP's own free licence, MIT for both players, Remotion's own: some companies pay |
| Charts and maps | Observable Plot for a quick chart, D3 for one nobody has made, MapLibre for real maps, Mermaid when the diagram lives in Markdown | ISC, ISC, BSD-3-Clause, MIT |
| Type | fontTools to keep only the letters in use. Fonts with an open licence, kept with the project | MIT |
| Copy | LanguageTool: spelling and grammar, in English and Spanish. Its public server receives the text: for private texts, run it on the computer | LGPL-2.1 |

## Which one for which idea

- **App screen.** The idea is in how the work is shown. Chrome and Playwright to look. Photos wherever people choose between things or places. Without and with this skill: `examples/screen-*.html`.
- **Brand page.** One strong thing: a photo, a film, a piece of type or something that works. FFmpeg, and Motion or GSAP if it moves. Without and with this skill: `examples/page-*.html`.
- **Phone.** The platform's own simulator when there is one: Xcode on a Mac, the Android emulator. Otherwise Playwright with touch, and a real phone before finishing. Without and with this skill: `examples/phone-*.html`.
- **Chart, map or diagram.** Try it first with the data on paper. D3 when the shape of the data is the idea. Without and with this skill: `examples/chart-*.html`, `examples/diagram-*.html`.
- **Motion.** CSS, and FFmpeg to see the frames one by one (`ffmpeg -i clip.webm -vf fps=20 frame-%03d.png`). Without and with this skill: `examples/motion-*.html`.
- **Slides and documents.** The format the user will edit. Typst or HTML only if nobody has to edit it. Without and with this skill: `examples/slide-*.html`.
- **Text.** No tool writes it better. Vale and LanguageTool catch slips; reading aloud catches the rest. Without and with this skill: `examples/words-*.html`, `examples/letter-*.html`.
