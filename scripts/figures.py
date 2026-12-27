"""글에 넣는 그래프(SVG)를 만듭니다. 경제 자료는 scripts/note_data.json(FRED 자료를 받아 둔 것)을 씁니다."""
import html, json, pathlib

DATA = json.loads((pathlib.Path(__file__).resolve().parent / "note_data.json").read_text(encoding="utf-8"))
W = 520
INK, MUT, GRID, BLUE, ORANGE = "#f3eee9", "#a59d96", "#2c2933", "#338ced", "#e76624"
esc = lambda s: html.escape(str(s), quote=True)


def _t(x, y, s, size=15, fill=MUT, anchor="start"):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}">{esc(s)}</text>'


def _wrap(title, h, body, cap):
    return (f'<figure class="fig"><figcaption><b>{esc(title)}</b></figcaption>'
            f'<svg viewBox="0 0 {W} {h}" role="img" aria-label="{esc(title)}">{"".join(body)}</svg>'
            f'<p class="cap">{cap}</p></figure>')


def _ym(d):
    return f"{d[2:4]}년 {int(d[5:7])}월"


def line(title, keys, names, unit, lo, hi, step, cap, digits=1):
    """꺾은선. 선은 최대 2개, 끝에 이름과 마지막 값을 적습니다."""
    H, L, R, T, B = 280, 44, 96, 16, 36
    out = []
    y = lambda v: T + (H - T - B) * (hi - v) / (hi - lo)
    v = lo
    while v <= hi + 1e-9:
        out.append(f'<line x1="{L}" x2="{W - R}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="{GRID}"/>' + _t(L - 8, y(v) + 5, f"{v:g}", anchor="end"))
        v += step
    ends = []
    for k, name, c in zip(keys, names, (BLUE, ORANGE)):
        s = DATA[k]
        n = len(s)
        x = lambda i: L + (W - L - R) * i / (n - 1)
        pts = " ".join(f"{x(i):.1f},{y(p[1]):.1f}" for i, p in enumerate(s))
        out.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>')
        out.append(f'<circle cx="{x(n - 1):.1f}" cy="{y(s[-1][1]):.1f}" r="4.5" fill="{c}" stroke="#141218" stroke-width="2"/>')
        w = max(8, (W - L - R) / n)
        out += [f'<rect x="{x(i) - w / 2:.1f}" y="{T}" width="{w:.1f}" height="{H - T - B}" fill="transparent"><title>{esc(name)} {p[0]}: {p[1]:g}{unit}</title></rect>'
                for i, p in enumerate(s)] if len(keys) == 1 else []
        ends.append([y(s[-1][1]), name, f"{s[-1][1]:.{digits}f}{unit}"])
        if k == keys[0]:
            for i, a in ((0, "start"), (n - 1, "end")):
                out.append(_t(x(i), H - 10, _ym(s[i][0]), anchor=a))
    ends.sort(key=lambda e: e[0])
    if len(ends) == 2 and ends[1][0] - ends[0][0] < 40:
        mid = (ends[0][0] + ends[1][0]) / 2
        ends[0][0], ends[1][0] = mid - 20, mid + 20
    for yy, name, val in ends:
        out.append(_t(W - R + 10, yy - 2, name) + _t(W - R + 10, yy + 16, val, 16, INK))
    return _wrap(title, H, out, cap)


def columns(title, key, unit, hi, step, cap):
    """세로 막대. 마지막 막대에만 값을 크게 적고 나머지는 작게 적습니다."""
    H, L, T, B = 280, 34, 26, 36
    s = DATA[key][-10:]
    y = lambda v: T + (H - T - B) * (hi - v) / hi
    bw = (W - L - 8) / len(s)
    out = []
    v = 0
    while v <= hi:
        out.append(f'<line x1="{L}" x2="{W - 8}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="{GRID}"/>' + _t(L - 8, y(v) + 5, f"{v:g}", anchor="end"))
        v += step
    for i, (d, val) in enumerate(s):
        x = L + bw * i + 7
        w = bw - 14
        q = (int(d[5:7]) - 1) // 3 + 1
        out.append(f'<path d="M{x:.1f},{y(0):.1f} V{min(y(val) + 4, y(0)):.1f} Q{x:.1f},{y(val):.1f} {x + 4:.1f},{y(val):.1f} H{x + w - 4:.1f} Q{x + w:.1f},{y(val):.1f} {x + w:.1f},{min(y(val) + 4, y(0)):.1f} V{y(0):.1f} Z" fill="{BLUE}"><title>{d[:4]}년 {q}분기: {val}{unit}</title></path>')
        out.append(_t(x + w / 2, y(val) - 7, f"{val:g}", 14, INK, "middle"))
        out.append(_t(x + w / 2, H - 10, f"{d[2:4]}.{q}", 13, anchor="middle"))
    return _wrap(title, H, out, cap)


def bars(title, rows, cap, hi=None, left=150):
    """가로 막대. rows = [(이름, 값, 표시할 글자)], 이름만 있으면 소제목."""
    hi = hi or max(r[1] for r in rows if len(r) > 1)
    out, y = [], 6
    for r in rows:
        if len(r) == 1:
            y += 10
            out.append(_t(0, y + 14, r[0], 15, INK))
            y += 26
            continue
        w = max(4, (W - left - 78) * r[1] / hi)
        out.append(_t(left - 10, y + 17, r[0], anchor="end"))
        out.append(f'<path d="M{left},{y + 3} H{left + w - 4:.1f} q4,0 4,4 V{y + 17} q0,4 -4,4 H{left} Z" fill="{BLUE}"><title>{esc(r[0])}: {esc(r[2])}</title></path>')
        out.append(_t(left + w + 8, y + 17, r[2], 15, INK))
        y += 29
    return _wrap(title, y + 4, out, cap)


def hours(title, rows, cap, start=6):
    """시장별 거래 시간. rows = [(이름, [(시작, 끝)...])], 시각은 start시부터 다음 날 start시까지(24 넘게 적음)."""
    L, T = 96, 30
    H = T + 34 * len(rows) + 8
    x = lambda h: L + (W - L - 14) * (h - start) / 24
    out = []
    for h in range(start, start + 25, 3):
        out.append(f'<line x1="{x(h):.1f}" x2="{x(h):.1f}" y1="{T - 6}" y2="{H - 6}" stroke="{GRID}"/>' + _t(x(h), 16, f"{h % 24}시", 13, anchor="middle"))
    for i, (n, spans) in enumerate(rows):
        y = T + 34 * i
        out.append(_t(L - 10, y + 19, n, anchor="end"))
        for a, b in spans:
            f = lambda q: f"{int(q) % 24}:{round((q % 1) * 60):02d}"
            out.append(f'<rect x="{x(a):.1f}" y="{y + 4}" width="{x(b) - x(a):.1f}" height="20" rx="4" fill="{BLUE}"><title>{esc(n)} {f(a)}~{f(b)}</title></rect>')
    return _wrap(title, H, out, cap)
