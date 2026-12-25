def summarize(rows):
    r = {}
    t = 0
    rf = 0
    n = 0
    sk = 0
    for x in rows:
        if x is None:
            sk = sk + 1
            continue
        a = x.get("amount")
        if a is None or a == "":
            sk = sk + 1
            continue
        if isinstance(a, str):
            try:
                a = float(a.replace(",", "."))
            except ValueError:
                sk = sk + 1
                continue
        c = (x.get("category") or "other").strip().lower()
        if c == "":
            c = "other"
        if a < 0:
            rf = rf + (-a)
            n = n + 1
            continue
        if c not in r:
            r[c] = 0
        r[c] = r[c] + a
        t = t + a
        n = n + 1
    o = {}
    for k in sorted(r, key=lambda k: (-r[k], k)):
        o[k] = round(r[k], 2)
    return {
        "by_category": o,
        "total": round(t, 2),
        "refunds": round(rf, 2),
        "net": round(t - rf, 2),
        "count": n,
        "skipped": sk,
        "top": next(iter(o), None),
    }
