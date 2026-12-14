#!/usr/bin/env python3
"""Draws every graphic on github.com/tushar-cr7 from live data.

Sources: GitHub's REST API (public repos, latest commit) and LeetCode's public
GraphQL endpoint (solve counts, submission calendar). Each sheet is written
twice, for GitHub's dark and light themes, as an SVG animated with CSS only;
every animation stops under prefers-reduced-motion and the static state shows
everything. Standard library only. If a source is unreachable, the last saved
data in data/state.json is kept - never guessed.
"""
from __future__ import annotations

import datetime as dt
import heapq
import json
import math
import os
import re
import sys
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets"
STATE = ROOT / "data" / "state.json"
README = ROOT / "README.md"
GH_USER, LC_USER = "tushar-cr7", "Tusharr_07"
FEATURED = ("REVORA", "DailyFlow", "A_star", "3D-Shearing")

MONO = ("ui-monospace,SFMono-Regular,'SF Mono','Cascadia Mono',Menlo,Consolas,"
        "'DejaVu Sans Mono','Liberation Mono',monospace")
CW = 0.6  # monospace advance width, in em


class Ink(dict):
    __getattr__ = dict.__getitem__


INKS = {
    "dark": Ink(bg0="#0f2027", bg1="#203a43", bg2="#2c5364", panel="#0a161c", ink="#e4f3f9", dim="#8db0bf",
                faint="#2b4c59", rule="#1c3a47", acc="#4FC3F7", acc2="#2c8fb0", dot="#1f3d4a", glow=True),
    "light": Ink(bg0="#f7fbfc", bg1="#edf5f8", bg2="#dfedf3", panel="#ffffff", ink="#0f2027", dim="#4e6a76",
                 faint="#b8ccd5", rule="#d6e4ea", acc="#0277bd", acc2="#2c5364", dot="#d0e1e8", glow=False),
}


# ── data ────────────────────────────────────────────────────────────────────

def http(url: str, data: bytes | None = None, headers: dict | None = None):
    req = urllib.request.Request(url, data=data, headers={"User-Agent": "tushar-cr7-profile", **(headers or {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read(), r.headers


def gh(path: str):
    headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    body, _ = http(f"https://api.github.com{path}", headers=headers)
    return json.loads(body)


def fetch_github() -> dict:
    repos = [r for r in gh(f"/users/{GH_USER}/repos?per_page=100&type=owner") if not r["fork"]]
    work = [r for r in repos if r["name"] != GH_USER]
    newest = max(work, key=lambda r: r["pushed_at"])
    commit = gh(f"/repos/{GH_USER}/{newest['name']}/commits?per_page=1")[0]
    return {
        "public_repos": len(repos),
        "repos": sorted(({"name": r["name"], "pushed_at": r["pushed_at"][:10], "language": r["language"]}
                         for r in repos), key=lambda r: r["name"].lower()),
        "latest": {"repo": newest["name"], "sha": commit["sha"][:7],
                   "message": commit["commit"]["message"].splitlines()[0],
                   "date": commit["commit"]["committer"]["date"][:10]},
    }


def fetch_leetcode() -> dict:
    year = dt.date.today().year
    query = """query($u:String!,$y:Int,$p:Int){matchedUser(username:$u){
      submitStatsGlobal{acSubmissionNum{difficulty count}}
      languageProblemCount{languageName problemsSolved}
      cur:userCalendar(year:$y){streak totalActiveDays submissionCalendar}
      prev:userCalendar(year:$p){submissionCalendar}}}"""
    payload = json.dumps({"query": query, "variables": {"u": LC_USER, "y": year, "p": year - 1}}).encode()
    body, _ = http("https://leetcode.com/graphql", payload,
                   {"Content-Type": "application/json", "Referer": f"https://leetcode.com/u/{LC_USER}/"})
    u = json.loads(body)["data"]["matchedUser"]
    solved = {x["difficulty"].lower(): x["count"] for x in u["submitStatsGlobal"]["acSubmissionNum"]}
    calendar: dict[str, int] = {}
    for part in (u["prev"], u["cur"]):
        for ts, n in json.loads(part["submissionCalendar"] or "{}").items():
            calendar[dt.datetime.fromtimestamp(int(ts), dt.timezone.utc).date().isoformat()] = n
    langs = sorted(((x["languageName"], x["problemsSolved"]) for x in u["languageProblemCount"]), key=lambda x: -x[1])
    return {
        "total": solved["all"], "easy": solved["easy"], "medium": solved["medium"], "hard": solved["hard"],
        "year": year, "active_days": u["cur"]["totalActiveDays"], "max_streak": u["cur"]["streak"],
        "languages": langs, "calendar": dict(sorted(calendar.items())),
    }


def lc_as_of(lc: dict) -> str:
    return lc.get("as_of") or max(lc["calendar"], default=dt.date.today().isoformat())


# ── svg primitives ──────────────────────────────────────────────────────────

def num(v) -> str:
    if isinstance(v, float):
        s = f"{v:.2f}".rstrip("0").rstrip(".")
        return "0" if s in ("-0", "") else s
    return str(v)


def el(tag: str, body: str | None = None, **kw) -> str:
    attrs = " ".join(f'{k.rstrip("_").replace("_", "-")}="{num(v)}"' for k, v in kw.items() if v is not None)
    return f"<{tag} {attrs}/>" if body is None else f"<{tag} {attrs}>{body}</{tag}>"


def T(x, y, s, fill, size=11, anchor=None, weight=None, ls=None, cls=None, opacity=None, tl=None, style=None):
    return el("text", escape(str(s)), x=x, y=y, fill=fill, font_size=size, text_anchor=anchor, font_weight=weight,
              letter_spacing=ls, class_=cls, opacity=opacity, textLength=tl,
              lengthAdjust="spacingAndGlyphs" if tl else None, style=style)


def L(x1, y1, x2, y2, stroke, w=1, dash=None, opacity=None, cls=None, style=None):
    return el("line", x1=x1, y1=y1, x2=x2, y2=y2, stroke=stroke, stroke_width=w, stroke_dasharray=dash,
              opacity=opacity, class_=cls, style=style)


def R(x, y, w, h, fill="none", stroke=None, sw=None, rx=None, dash=None, opacity=None, cls=None, style=None, **kw):
    return el("rect", x=x, y=y, width=w, height=h, fill=fill, stroke=stroke, stroke_width=sw, rx=rx,
              stroke_dasharray=dash, opacity=opacity, class_=cls, style=style, **kw)


def P(d, stroke=None, w=1, fill="none", dash=None, opacity=None, cls=None, style=None, **kw):
    return el("path", d=d, stroke=stroke, stroke_width=w, fill=fill, stroke_dasharray=dash, opacity=opacity,
              class_=cls, style=style, **kw)


def C(cx, cy, r, fill="none", stroke=None, sw=None, cls=None, style=None, opacity=None):
    return el("circle", cx=cx, cy=cy, r=r, fill=fill, stroke=stroke, stroke_width=sw, class_=cls, style=style,
              opacity=opacity)


def G(body, cls=None, style=None, **kw):
    return el("g", body, class_=cls, style=style, **kw)


def width(s: str, size: float, ls: float = 0) -> float:
    return len(s) * (CW * size + ls)


def doc(W: int, H: int, k: Ink, title: str, body: str, css: str = "", defs: str = "") -> str:
    glow = ('<filter id="glow" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="2.2" '
            'result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
            if k.glow else '<filter id="glow"><feMerge><feMergeNode in="SourceGraphic"/></feMerge></filter>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
            f'aria-label="{escape(title, {chr(34): "&quot;"})}"><title>{escape(title)}</title>'
            f'<style>text{{font-family:{MONO}}}'
            '@keyframes on{from{opacity:0}to{opacity:1}}@keyframes blink{50%{opacity:0}}'
            f'{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>'
            f'<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{k.bg0}"/>'
            f'<stop offset=".6" stop-color="{k.bg1}"/><stop offset="1" stop-color="{k.bg2}"/></linearGradient>'
            f'<pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse">'
            f'<circle cx="1" cy="1" r=".8" fill="{k.dot}"/></pattern>{glow}{defs}</defs>'
            f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="12" fill="url(#bg)" stroke="{k.faint}"/>'
            f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12" fill="url(#dots)"/>{body}</svg>')


def pill(k: Ink, right: float, y: float, text: str, done: bool) -> str:
    w = width(text, 9) + 18
    return (R(right - w, y, w, 17, fill=k.panel, stroke=k.acc, sw=1, rx=8.5, dash=None if done else "3 2")
            + T(right - w / 2, y + 12, text, k.acc, 9, "middle", 700, .3))


def card_head(k: Ink, W: int, name: str, role: str, status: str, done: bool) -> str:
    return (T(16, 23, name, k.acc, 12.5, weight=700, ls=1.2)
            + T(16 + width(name, 12.5, 1.2) + 10, 23, role, k.dim, 10)
            + pill(k, W - 14, 10, status, done) + L(12, 34, W - 12, 34, k.rule))


def pct(t: float, cycle: float) -> str:
    return f"{min(100.0, max(0.0, 100 * t / cycle)):.2f}%"


class Route:
    """A dot that travels through waypoints; CSS keyframes, no SMIL."""

    def __init__(self, name: str, pts: list[tuple[float, float, float]], speed: float, cycle: float):
        self.name, self.cycle, self.at = name, cycle, []
        t, frames = 0.0, []
        x, y, hold = pts[0]
        frames += [(t, x, y, 0)]
        t += 90
        frames += [(t, x, y, 1)]
        self.at.append(t)
        if hold:
            t += hold
            frames += [(t, x, y, 1)]
        for nx, ny, hold in pts[1:]:
            t += math.hypot(nx - x, ny - y) / speed
            x, y = nx, ny
            frames += [(t, x, y, 1)]
            self.at.append(t)
            if hold:
                t += hold
                frames += [(t, x, y, 1)]
        t += 160
        frames += [(t, x, y, 0)]
        self.end = t
        body = "".join(f"{pct(f, cycle)}{{transform:translate({num(fx)}px,{num(fy)}px);opacity:{o}}}"
                       for f, fx, fy, o in frames)
        self.css = f"@keyframes {name}{{{body}100%{{transform:translate({num(x)}px,{num(y)}px);opacity:0}}}}"

    def anim(self, delay: float) -> str:
        return f"animation:{self.name} {self.cycle:.0f}ms linear {delay:.0f}ms infinite both"


def pulse(name: str, t_on: float, t_off: float, cycle: float, peak: float = 1.0) -> str:
    """Opacity 0 → peak at t_on, back to 0 by t_off."""
    return (f"@keyframes {name}{{0%,{pct(max(0, t_on - 1), cycle)}{{opacity:0}}{pct(t_on + 60, cycle)}{{opacity:{peak}}}"
            f"{pct(t_off - 200, cycle)}{{opacity:{peak}}}{pct(t_off, cycle)},100%{{opacity:0}}}}")


# ── sheet: hero terminal ───────────────────────────────────────────────────

PIXELS = {
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "J": ["00111", "00010", "00010", "00010", "00010", "10010", "01100"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "I": ["01110", "00100", "00100", "00100", "00100", "00100", "01110"],
    " ": ["00000"] * 7,
}


def hero(k: Ink, s: dict) -> str:
    W, H = 720, 396
    rev = dt.date.today().isoformat()
    out = []
    # title bar
    out.append(T(16, 20, "tushar@srm: ~/profile — zsh", k.dim, 10.5))
    out.append(T(W - 16, 20, f"rev {rev}", k.dim, 10.5, "end"))
    out.append(C(W - 16 - width(f"rev {rev}", 10.5) - 12, 16.5, 3.2, fill=k.acc, style="animation:blink 1.6s steps(1) infinite"))
    out.append(T(W - 16 - width(f"rev {rev}", 10.5) - 20, 20, "live", k.acc, 10.5, "end"))
    out.append(L(12, 30, W - 12, 30, k.rule))
    # pixel banner
    pitch, sq, x0, y0 = 5.5, 4.6, 28, 48
    cells = []
    col = 0
    for ch in "TUSHAR JOSHI":
        for cx in range(5):
            delay = 40 + col * 11
            for ry, row in enumerate(PIXELS[ch]):
                if row[cx] == "1":
                    cells.append(R(x0 + col * pitch, y0 + ry * pitch, sq, sq, fill=k.acc, rx=.6,
                                   style=f"animation:px 420ms ease-out {delay}ms both"))
            col += 1
        col += 1
    out.append(G("".join(cells), filter="url(#glow)"))
    bx = W - 28
    out.append(T(bx, 60, "BACKEND / SOFTWARE ENGINEERING", k.acc, 10.5, "end", 700, .8))
    out.append(T(bx, 77, "B.TECH CSE · SRM IST · CLASS OF 2028", k.dim, 10, "end"))
    out.append(T(bx, 94, "OPEN TO SUMMER 2027 INTERNSHIPS", k.ink, 10, "end", 700))
    out.append(L(28, 104, W - 28, 104, k.acc2, 1, cls="rule"))
    # terminal panel
    out.append(R(12, 114, W - 24, H - 126, fill=k.panel, stroke=k.faint, rx=8))
    size, lh, x, y = 12.5, 19.5, 28, 138
    cw = CW * size
    prompt = "tushar@srm:~$"
    cmd_x = x + (len(prompt) + 1) * cw
    css, t = [], 900.0
    rows: list[str] = []

    def row(body: str, at: float):
        rows.append(G(body, style=f"animation:on 1ms linear {at:.0f}ms both"))

    def typed(cmd: str, at: float, yy: float) -> float:
        n = len(cmd)
        w = n * cw
        dur = n * 55
        name = f"ty{len(css)}"
        css.append(f"@keyframes {name}{{from{{transform:translateX(0);opacity:1}}to{{transform:translateX({w:.1f}px);opacity:1}}}}")
        cover = (R(cmd_x - 1, yy - size, w + cw + 4, lh - 2, fill=k.panel)
                 + R(cmd_x, yy - size + 1, cw, size + 2, fill=k.acc, opacity=.85))
        row(T(x, yy, prompt, k.acc2, size, weight=700) + T(cmd_x, yy, cmd, k.ink, size, weight=700, tl=round(w, 1))
            + G(cover, cls="ty", style=f"animation:{name} {dur}ms steps({n}) {at + 120:.0f}ms both,"
                                       f"on 1ms linear {at + 120 + dur + 140:.0f}ms reverse both"), at)
        return at + 120 + dur + 140

    def line(yy: float, body: str, at: float):
        row(body, at)

    # whoami
    t = typed("whoami", t, y)
    line(y + lh, T(x, y + lh, "tushar joshi · b.tech cse, 3rd year · srm institute of science and technology",
                   k.ink, size), t)
    t += 260
    y2 = y + 2 * lh
    t = typed("cat ./seeking", t, y2)
    line(y2 + lh, T(x, y2 + lh, "backend / software engineering internship · summer 2027", k.acc, size, weight=700), t)
    t += 260
    y3 = y2 + 2 * lh
    t = typed("systems --featured", t, y3)
    c1, c2 = x + 14 * cw, x + 62 * cw
    hdr = T(x, y3 + lh, "NAME", k.dim, size) + T(c1, y3 + lh, "WHAT", k.dim, size) + T(c2, y3 + lh, "STATE", k.dim, size)
    line(y3 + lh, hdr, t)
    table = [("revora/", "revenue recovery · ai proposes, rules decide", "◐ in progress", k.acc),
             ("dailyflow/", "local-first windows planner · electron+sqlite", "● shipped v0.1.0", k.acc),
             ("a_star/", "a* pathfinding visualizer", "● live demo", k.acc2),
             ("3d-shearing/", "3d shear transformation demo", "● live demo", k.acc2)]
    for i, (a, b, c, colr) in enumerate(table):
        yy = y3 + (i + 2) * lh
        line(yy, T(x, yy, a, k.ink, size, weight=700) + T(c1, yy, b, k.ink, size) + T(c2, yy, c, colr, size, weight=700),
             t + 90 * (i + 1))
    t += 90 * 5 + 260
    y4 = y3 + 6 * lh
    t = typed("stack --by-evidence", t, y4)
    line(y4 + lh, T(x, y4 + lh, "python fastapi postgresql xgboost", k.ink, size)
         + T(x + 34 * cw, y4 + lh, "│", k.faint, size)
         + T(x + 36 * cw, y4 + lh, "typescript react electron sqlite", k.ink, size)
         + T(x + 69 * cw, y4 + lh, "│", k.faint, size)
         + T(x + 71 * cw, y4 + lh, "c++ java", k.ink, size), t)
    t += 260
    y5 = y4 + 2 * lh
    row(T(x, y5, prompt, k.acc2, size, weight=700)
        + R(cmd_x, y5 - size + 1, cw, size + 2, fill=k.acc, style="animation:blink 1.1s steps(1) infinite"), t)
    out += rows
    if k.glow:  # faint scanlines over the panel
        out.append(R(13, 115, W - 26, H - 128, fill="url(#scan)", rx=8))
    defs = ('<pattern id="scan" width="4" height="3" patternUnits="userSpaceOnUse">'
            '<rect width="4" height="1" fill="#ffffff" opacity=".028"/></pattern>')
    style = ("@keyframes px{0%{opacity:0;transform:translateY(-3px)}60%{opacity:1}100%{opacity:1;transform:none}}"
             ".ty{opacity:0}.rule{transform-box:fill-box;transform-origin:left;animation:grow 900ms ease-out 200ms both}"
             "@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}" + "".join(css))
    title = ("Terminal session. whoami: Tushar Joshi, B.Tech CSE 3rd year, SRM Institute of Science and Technology, "
             "class of 2028. Seeking: backend / software engineering internship, summer 2027. Featured systems: "
             "REVORA, revenue recovery where AI proposes and rules decide, in progress; DailyFlow, local-first "
             "Windows planner on Electron and SQLite, shipped v0.1.0; A* pathfinding visualizer, live demo; "
             "3D shear transformation demo, live demo. Stack: Python, FastAPI, PostgreSQL, XGBoost, TypeScript, "
             "React, Electron, SQLite, C++, Java.")
    return doc(W, H, k, title, "".join(out), style, defs)


# ── sheet: REVORA decision pipeline ─────────────────────────────────────────

CARD_W, CARD_H = 400, 240


def revora(k: Ink, s: dict) -> str:
    W, H = CARD_W, CARD_H
    out = [card_head(k, W, "REVORA", "decision pipeline", "in progress", False)]
    hdr = lambda x, label: T(x, 50, label, k.dim, 8, weight=700, ls=1)
    out += [hdr(14, "SIGNALS"), hdr(112, "PROPOSE"), hdr(200, "DECIDE"), hdr(290, "ACT · SIMULATED")]
    srcs = [("failed card", 70), ("checkout", 94), ("renewal", 118), ("invoice", 142)]
    acts = [("retry", 66), ("payment link", 87), ("reminder", 108), ("escalate", 129), ("do nothing", 150)]
    mid = 106
    wires = []
    for _, cy in srcs:
        wires.append(P(f"M92 {cy}C103 {cy} 101 {mid} 112 {mid}", k.faint, 1))
    wires.append(L(188, mid, 200, mid, k.faint))
    for _, cy in acts:
        wires.append(P(f"M276 {mid}C284 {mid} 282 {cy} 290 {cy}", k.faint, 1))
    wires.append(L(238, 152, 238, 176, k.faint, 1, "3 3"))
    wires.append(L(338, 158, 338, 176, k.faint))
    out.append("".join(wires))
    # packets go under the nodes so they vanish inside them
    cycle, speed = 7200.0, .13
    plans = [(0, 0), (1, 1), (2, None), (3, 2), (0, 3), (1, 4)]
    css, packets, flashes, ticks = [], [], [], []
    for i, (si, ai) in enumerate(plans):
        sy = srcs[si][1]
        pts = [(92, sy, 0), (112, mid, 0), (150, mid, 260), (188, mid, 0), (200, mid, 0), (238, mid, 240)]
        if ai is None:
            pts += [(238, mid, 300), (238, 152, 0), (238, 187, 120)]
        else:
            ay = acts[ai][1]
            pts += [(276, mid, 0), (290, ay, 0), (302, ay, 160)]
        r = Route(f"rv{i}", pts, speed, cycle)
        css.append(r.css)
        delay = -i * cycle / len(plans)
        packets.append(C(0, 0, 3.6, fill=k.acc, stroke=k.panel, sw=1, cls="pk", style=r.anim(delay)))
        arrive = r.at[-1]
        css.append(pulse(f"rvm{i}", r.at[1], max(r.at[3] + 120, r.at[1] + 400), cycle))
        flashes.append(G(R(112, 76, 76, 60, stroke=k.acc, sw=2, rx=4),
                         style=f"animation:rvm{i} {cycle:.0f}ms linear {delay:.0f}ms infinite both", opacity=0))
        if ai is not None:
            css.append(pulse(f"rvq{i}", r.at[4], max(r.at[6] + 120, r.at[4] + 400), cycle))
            flashes.append(G(R(200, 60, 76, 92, stroke=k.acc, sw=2.2, rx=4),
                             style=f"animation:rvq{i} {cycle:.0f}ms linear {delay:.0f}ms infinite both", opacity=0))
        if ai is None:
            gate_t = r.at[5]
            css.append(pulse(f"rvg{i}", gate_t, gate_t + 900, cycle))
            flashes.append(G(R(200, 60, 76, 92, fill="none", stroke=k.acc, sw=2.4, rx=4)
                             + T(246, 168, "blocked → logged", k.acc, 8, weight=700),
                             style=f"animation:rvg{i} {cycle:.0f}ms linear {delay:.0f}ms infinite both", opacity=0))
        else:
            css.append(pulse(f"rva{i}", arrive - 120, arrive + 700, cycle, .9))
            ay = acts[ai][1]
            flashes.append(G(R(290, ay - 8, 96, 16, fill=k.acc, rx=3, opacity=.28),
                             style=f"animation:rva{i} {cycle:.0f}ms linear {delay:.0f}ms infinite both", opacity=0))
        css.append(pulse(f"rvt{i}", r.end - 100, cycle * .97, cycle))
        ticks.append(R(258 + i * 20, 181, 12, 12, fill="none" if ai is None else k.acc, stroke=k.acc, sw=1, rx=2,
                       style=f"animation:rvt{i} {cycle:.0f}ms linear {delay:.0f}ms infinite both", opacity=0))
    out.append(G("".join(packets), filter="url(#glow)"))
    # nodes
    nodes = []
    for label, cy in srcs:
        nodes.append(R(14, cy - 9, 78, 18, fill=k.panel, stroke=k.faint, rx=3) + T(22, cy + 3.5, label, k.ink, 9))
    nodes.append(R(112, 76, 76, 60, fill=k.panel, stroke=k.acc2, rx=4)
                 + T(150, 94, "model", k.ink, 10, "middle", 700) + T(150, 109, "XGBoost", k.acc, 9.5, "middle")
                 + T(150, 125, "P(recover)·EV", k.dim, 8, "middle"))
    rules = ["retries ≤ 2", "cooldown 6h", "1 contact/day", "≤ ₹25k auto", "fail-closed"]
    nodes.append(R(200, 60, 76, 92, fill=k.panel, stroke=k.acc, sw=1.4, rx=4)
                 + L(205, 64, 205, 148, k.acc, .8, "2 2") + L(271, 64, 271, 148, k.acc, .8, "2 2")
                 + T(238, 76, "POLICY", k.acc, 9, "middle", 800, 1)
                 + "".join(T(238, 92 + j * 12, r_, k.dim, 7.6, "middle") for j, r_ in enumerate(rules)))
    for label, cy in acts:
        nodes.append(R(290, cy - 8, 96, 16, fill=k.panel, stroke=k.faint, rx=3) + T(298, cy + 3.3, label, k.ink, 8.8))
    nodes.append(R(14, 176, 372, 22, fill=k.panel, stroke=k.acc2, rx=4)
                 + T(22, 191, "AUDIT LOG", k.acc, 8.5, weight=800, ls=1)
                 + T(84, 191, "every action + non-action", k.dim, 8.2))
    out.append("".join(nodes))
    out.append("".join(flashes) + "".join(ticks))
    out.append(C(18, 219, 3.4, fill=k.acc) + T(26, 222, "allowed by policy", k.dim, 8.2)
               + C(126, 219, 3.4, fill="none", stroke=k.acc) + T(134, 222, "blocked, still logged", k.dim, 8.2)
               + T(W - 14, 222, "payments simulated", k.dim, 8.2, "end"))
    style = ".pk{opacity:0}" + "".join(css)
    title = ("REVORA decision pipeline. Payment signals (failed card, abandoned checkout, failed renewal, overdue "
             "invoice) go to an XGBoost model that estimates recovery probability and ranks actions by expected "
             "value. A deterministic policy gate (at most 2 retries, 6 hour cooldown, 1 contact per day, automatic "
             "recovery up to 25,000 rupees, fail-closed) has the final say. Allowed actions: retry, payment link, "
             "reminder, escalate or do nothing; execution is simulated. Every action and every blocked action is "
             "written to the audit log.")
    return doc(W, H, k, title, "".join(out), style)


# ── sheet: DailyFlow process model ──────────────────────────────────────────

def dailyflow(k: Ink, s: dict) -> str:
    W, H = CARD_W, CARD_H
    out = [card_head(k, W, "DAILYFLOW", "electron process model", "v0.1.0 shipped", True)]
    hdr = lambda x, label: T(x, 50, label, k.dim, 8, weight=700, ls=1)
    out += [hdr(14, "RENDERER"), hdr(134, "PRELOAD"), hdr(228, "MAIN"), hdr(322, "STORE")]
    req, res = 92, 118
    wires = ""
    for x1, x2 in ((112, 134), (206, 228), (300, 322)):
        wires += L(x1, req, x2 - 4, req, k.faint) + P(f"M{x2 - 7} {req - 3}L{x2 - 3} {req}L{x2 - 7} {req + 3}", k.faint)
        wires += L(x2, res, x1 + 4, res, k.faint) + P(f"M{x1 + 7} {res - 3}L{x1 + 3} {res}L{x1 + 7} {res + 3}", k.faint)
    wires += L(123, 58, 123, 160, k.acc2, 1, "2 3")
    out.append(wires)
    channels = ["task:create", "daily:log-focus-session", "engagement:get-stats", "analytics:get-data"]
    cycle, speed = 12000.0, .28
    css, packets, labels, checks = [], [], [], []
    for i, ch in enumerate(channels):
        r = Route(f"df{i}", [(112, req, 0), (170, req, 140), (264, req, 120), (354, req, 220),
                             (354, res, 0), (264, res, 100), (170, res, 0), (112, res, 0), (70, res, 60)], speed, cycle)
        css.append(r.css)
        delay = -i * cycle / len(channels)
        packets.append(C(0, 0, 3.4, fill=k.acc, stroke=k.panel, sw=1, cls="pk", style=r.anim(delay)))
        css.append(pulse(f"dfl{i}", 0, min(r.end + 100, cycle / len(channels) - 60), cycle))
        for j, (bx, bw) in ((1, (134, 72)), (2, (228, 72)), (3, (322, 64)), (8, (14, 98))):
            css.append(pulse(f"dfb{i}{j}", r.at[j] - 80, r.at[j] + 420, cycle))
            checks.append(G(R(bx, 58 if bx != 322 else 61, bw, 96 if bx != 322 else 90, stroke=k.acc, sw=2, rx=4), opacity=0,
                            style=f"animation:dfb{i}{j} {cycle:.0f}ms linear {delay:.0f}ms infinite both"))
        labels.append(T(120, 191, f"ipcRenderer.invoke('{ch}')", k.ink, 8.6, opacity=0,
                        style=f"animation:dfl{i} {cycle:.0f}ms linear {delay:.0f}ms infinite both"))
        css.append(pulse(f"dfc{i}", r.at[1] - 60, r.at[1] + 600, cycle))
        checks.append(G(T(170, 145, "✓ validated", k.acc, 8, "middle", 700), opacity=0,
                        style=f"animation:dfc{i} {cycle:.0f}ms linear {delay:.0f}ms infinite both"))
    out.append(G("".join(packets), filter="url(#glow)"))
    circ = 2 * math.pi * 15
    box = lambda x, w: R(x, 58, w, 96, fill=k.panel, stroke=k.faint, rx=4)
    out.append(box(14, 98) + T(63, 74, "react 19 ui", k.ink, 9, "middle", 700)
               + C(63, 103, 15, stroke=k.faint, sw=3)
               + C(63, 103, 15, stroke=k.acc, sw=3, cls="ring",
                   style=f"stroke-dasharray:{circ:.1f};transform:rotate(-90deg);transform-origin:63px 103px")
               + T(63, 106.5, "25m", k.acc, 9, "middle", 700)
               + T(63, 134, "sandboxed", k.dim, 8, "middle") + T(63, 146, "no node access", k.dim, 8, "middle"))
    out.append(box(134, 72) + T(170, 84, "context", k.ink, 9, "middle", 700) + T(170, 97, "bridge", k.ink, 9, "middle", 700)
               + T(170, 134, "typed api", k.dim, 8, "middle"))
    out.append(box(228, 72) + T(264, 84, "ipc", k.ink, 9, "middle", 700) + T(264, 97, "handlers", k.ink, 9, "middle", 700)
               + T(264, 134, "repositories", k.dim, 8, "middle") + T(264, 146, "services", k.dim, 8, "middle"))
    cyl = (f"M322 68v76a32 7 0 0 0 64 0v-76" + "")
    out.append(P(cyl, k.acc2, 1.2, fill=k.panel) + el("ellipse", cx=354, cy=68, rx=32, ry=7, fill=k.panel, stroke=k.acc2,
                                                       stroke_width=1.2)
               + T(354, 98, "SQLite", k.acc, 9.5, "middle", 800) + T(354, 112, "WAL", k.dim, 8, "middle")
               + T(354, 136, "on device", k.dim, 8, "middle"))
    out.append("".join(checks))
    out.append(R(14, 176, 372, 22, fill=k.panel, stroke=k.acc2, rx=4) + T(22, 191, "IPC", k.acc, 8.5, weight=800, ls=1)
               + "".join(labels))
    out.append(T(14, 222, "contextIsolation · sandbox · nodeIntegration:false", k.dim, 8.2)
               + T(W - 14, 222, "local-first", k.dim, 8.2, "end"))
    style = (".pk{opacity:0}.ring{animation:ring 6s linear infinite}"
             f"@keyframes ring{{from{{stroke-dashoffset:0}}to{{stroke-dashoffset:{circ:.1f}}}}}" + "".join(css))
    title = ("DailyFlow Electron process model. The React 19 renderer is sandboxed with no Node access; it calls a "
             "typed context-bridge API in the preload script, which forwards IPC calls such as task:create, "
             "daily:log-focus-session, engagement:get-stats and analytics:get-data to handlers and repositories in "
             "the main process, which read and write a local SQLite database in WAL mode. contextIsolation and "
             "sandbox on, nodeIntegration off. Local-first: data stays on the device.")
    return doc(W, H, k, title, "".join(out), style)


# ── sheet: A* on a grid (the real algorithm, run here) ──────────────────────

def search(cols: int, rows: int, walls: set, start, goal, heuristic: bool):
    def h(p):
        return abs(p[0] - goal[0]) + abs(p[1] - goal[1]) if heuristic else 0
    heap, g, came, done, order, n = [(h(start), h(start), 0, start)], {start: 0}, {}, set(), [], 0
    while heap:
        _, _, _, cur = heapq.heappop(heap)
        if cur in done:
            continue
        done.add(cur)
        order.append(cur)
        if cur == goal:
            break
        for dx, dy in ((1, 0), (0, 1), (0, -1), (-1, 0)):
            nb = (cur[0] + dx, cur[1] + dy)
            if not (0 <= nb[0] < cols and 0 <= nb[1] < rows) or nb in walls:
                continue
            if g[cur] + 1 < g.get(nb, 1 << 30):
                g[nb], came[nb] = g[cur] + 1, cur
                n += 1
                heapq.heappush(heap, (g[nb] + h(nb), h(nb), -n, nb))
    path = [goal]
    while path[-1] != start:
        path.append(came[path[-1]])
    return order, path[::-1]


def astar(k: Ink, s: dict) -> str:
    W, H = CARD_W, CARD_H
    cols, rows, cell, gx, gy = 22, 9, 16, 24, 44
    walls = ({(6, r) for r in range(0, 7)} | {(12, r) for r in range(2, 9)} | {(16, r) for r in range(0, 6)}
             | {(9, r) for r in range(3, 6)})
    start, goal = (1, 4), (20, 4)
    order, path = search(cols, rows, walls, start, goal, True)
    d_order, _ = search(cols, rows, walls, start, goal, False)
    out = [card_head(k, W, "A*", "f(n) = g(n) + h(n)", "live demo", True)]
    grid = "".join(L(gx + c * cell, gy, gx + c * cell, gy + rows * cell, k.rule, .6) for c in range(cols + 1))
    grid += "".join(L(gx, gy + r * cell, gx + cols * cell, gy + r * cell, k.rule, .6) for r in range(rows + 1))
    out.append(grid)
    out.append("".join(R(gx + c * cell + 1, gy + r * cell + 1, cell - 2, cell - 2, fill=k.dim, fill_opacity=.45, rx=2) for c, r in walls))
    cycle, buckets = 7600.0, 16
    explore_end = .55 * cycle
    css, cells = [], []
    for b in range(buckets):
        t_on = 300 + (explore_end - 300) * b / buckets
        css.append(f"@keyframes as{b}{{0%,{pct(t_on, cycle)}{{opacity:0}}{pct(t_on + 80, cycle)}{{opacity:1}}"
                   f"{pct(.9 * cycle, cycle)}{{opacity:1}}{pct(.96 * cycle, cycle)},100%{{opacity:0}}}}")
    for i, (c, r) in enumerate(order):
        if (c, r) in (start, goal):
            continue
        b = min(buckets - 1, i * buckets // len(order))
        cells.append(R(gx + c * cell + 1.5, gy + r * cell + 1.5, cell - 3, cell - 3, fill=k.acc, rx=2, fill_opacity=.3,
                       style=f"animation:as{b} {cycle:.0f}ms linear infinite both"))
    out.append(G("".join(cells)))
    pts = " ".join(f"{gx + c * cell + cell / 2:.0f},{gy + r * cell + cell / 2:.0f}" for c, r in path)
    css.append(f"@keyframes asp{{0%,{pct(explore_end, cycle)}{{stroke-dashoffset:1;opacity:1}}"
               f"{pct(explore_end + 1100, cycle)}{{stroke-dashoffset:0;opacity:1}}{pct(.9 * cycle, cycle)}"
               f"{{stroke-dashoffset:0;opacity:1}}{pct(.96 * cycle, cycle)},100%{{stroke-dashoffset:0;opacity:0}}}}")
    out.append(el("polyline", points=pts, fill="none", stroke=k.acc, stroke_width=3, stroke_linecap="round",
                  stroke_linejoin="round", pathLength=1, stroke_dasharray=1, filter="url(#glow)",
                  style=f"animation:asp {cycle:.0f}ms linear infinite both"))
    for (c, r), lab in ((start, "S"), (goal, "G")):
        out.append(R(gx + c * cell + 1, gy + r * cell + 1, cell - 2, cell - 2, fill=k.panel, stroke=k.acc, sw=1.5, rx=2)
                   + T(gx + c * cell + cell / 2, gy + r * cell + 12, lab, k.acc, 10, "middle", 800))
    steps = len(path) - 1
    out.append(T(14, 208, f"A*        expanded {len(order):>3} cells · path {steps} steps", k.ink, 9, weight=700)
               + T(14, 222, f"Dijkstra  expanded {len(d_order):>3} cells on the same grid", k.dim, 9)
               + T(W - 14, 222, "manhattan h(n)", k.dim, 8.2, "end"))
    title = (f"A* search on a {cols} by {rows} grid with walls: the frontier expands from S toward G guided by "
             f"f(n) = g(n) + h(n) with a Manhattan heuristic, expanding {len(order)} cells to find a "
             f"{steps}-step shortest path; Dijkstra on the same grid expands {len(d_order)} cells.")
    return doc(W, H, k, title, "".join(out), "".join(css))


# ── sheet: 3D shear (flipbook of real matrix products) ──────────────────────

def shearing(k: Ink, s: dict) -> str:
    W, H = CARD_W, CARD_H
    out = [card_head(k, W, "3D SHEARING", "computer graphics", "live demo", True)]
    cx, cy, sc = 112, 124, 62
    verts = [(x, y, z) for x in (-.5, .5) for y in (-.5, .5) for z in (-.5, .5)]
    edges = [(a, b) for a in range(8) for b in range(a + 1, 8) if sum(verts[a][i] != verts[b][i] for i in range(3)) == 1]

    def proj(v):
        x, y, z = v
        return cx + (x - z) * .866 * sc, cy + (x + z) * .5 * sc - y * sc

    def shear(m):
        return [(v[0] + m["sxy"] * v[1] + m["sxz"] * v[2], m["syx"] * v[0] + v[1] + m["syz"] * v[2],
                 m["szx"] * v[0] + m["szy"] * v[1] + v[2]) for v in verts]

    ghost = "".join(L(*proj(verts[a]), *proj(verts[b]), k.faint, 1, "3 3") for a, b in edges)
    out.append(ghost)
    phases = [("sxy", "x' = x + {v}·y", "shear x by y"), ("szy", "z' = z + {v}·y", "shear z by y"),
              ("syx", "y' = y + {v}·x", "shear y by x")]
    keys = [["", "sxy", "sxz"], ["syx", "", "syz"], ["szx", "szy", ""]]
    per, cycle = 16, 6000.0
    n = per * len(phases)
    mx, my = 236, 70
    out.append(T(mx, 58, "SHEAR MATRIX", k.dim, 8, weight=700, ls=1)
               + P(f"M{mx + 6} {my}h-4v62h4", k.ink, 1.2) + P(f"M{mx + 146} {my}h4v62h-4", k.ink, 1.2))
    frames = []
    for fi in range(n):
        p, j = divmod(fi, per)
        key, eq, name = phases[p]
        val = .62 * math.sin(math.pi * j / per)
        m = {kk: 0.0 for kk in ("sxy", "sxz", "syx", "syz", "szx", "szy")}
        m[key] = val
        vs = shear(m)
        body = "".join(L(*proj(vs[a]), *proj(vs[b]), k.acc, 1.6) for a, b in edges)
        top = [proj(vs[i]) for i in (2, 3, 7, 6)]  # y = +.5 face
        body = P("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in top) + "Z", fill=k.acc, opacity=.12) + body
        body = G(body, filter="url(#glow)")
        for r_, row in enumerate(keys):
            for c_, kk in enumerate(row):
                txt, hot = ("1", False) if not kk else (f"{m[kk]:.2f}", kk == key)
                body += T(mx + 38 + c_ * 46, my + 17 + r_ * 20, txt, k.acc if hot else (k.ink if not kk else k.dim),
                          10, "end", 700 if hot or not kk else None)
        body += T(mx, 160, eq.format(v=f"{val:.2f}"), k.acc, 10, weight=700) + T(mx, 176, name, k.dim, 8.6)
        frames.append(G(body, cls=f"f{' f0' if fi == 0 else ''}",
                        style=f"animation-delay:{-(n - fi) % n * cycle / n:.0f}ms"))
    out.append("".join(frames))
    out.append(T(14, 208, "the cube is redrawn from M·v for every frame", k.dim, 8.4)
               + T(14, 222, "6 shear factors · one animated at a time", k.dim, 8.4)
               + T(W - 14, 222, "dashed = original", k.dim, 8.2, "end"))
    hold = 100 / n - .02
    style = (f".f{{opacity:0;animation:flip {cycle:.0f}ms linear infinite}}.f0{{opacity:1}}"
             f"@keyframes flip{{0%,{hold:.3f}%{{opacity:1}}{hold + .001:.3f}%,100%{{opacity:0}}}}")
    title = ("3D shear transformation: a wireframe cube is multiplied by a 3 by 3 shear matrix with six shear "
             "factors; the animation varies one factor at a time (x by y, z by y, y by x) from 0 to 0.62 and back, "
             "showing the matrix values, against a dashed outline of the original cube.")
    return doc(W, H, k, title, "".join(out), style)


# ── sheet: stack ↔ evidence map ─────────────────────────────────────────────

PROJECTS = ["REVORA", "DailyFlow", "A_star", "3D-Shearing", "DailyFlow-Website", "DSA-in-Cpp",
            "Java apps ×3", "Password-Manager-PY-", "DBMS-SQL-Practice"]
LEFT = [("LANGUAGES", [("Python", ["REVORA", "A_star", "Password-Manager-PY-"]),
                       ("TypeScript", ["REVORA", "DailyFlow", "DailyFlow-Website"]),
                       ("JavaScript", ["A_star", "3D-Shearing"]),
                       ("HTML/CSS", ["A_star", "3D-Shearing"]),
                       ("C++", ["DSA-in-Cpp"]),
                       ("Java", ["Java apps ×3"]),
                       ("SQL", ["REVORA", "DBMS-SQL-Practice"])]),
        ("DATA & ML", [("PostgreSQL", ["REVORA"]), ("SQLite", ["DailyFlow"]), ("XGBoost", ["REVORA"])])]
RIGHT = [("FRAMEWORKS", [("FastAPI", ["REVORA"]),
                         ("React", ["REVORA", "DailyFlow", "DailyFlow-Website"]),
                         ("Next.js", ["REVORA", "DailyFlow-Website"]),
                         ("Tailwind", ["REVORA", "DailyFlow", "DailyFlow-Website"]),
                         ("Vite", ["DailyFlow"]), ("Electron", ["DailyFlow"])]),
         ("TEST & SHIP", [("pytest", ["REVORA"]), ("Vitest", ["DailyFlow"]), ("Vercel", ["DailyFlow-Website"]),
                          ("Netlify", ["A_star", "3D-Shearing"])])]


def stackmap(k: Ink, s: dict) -> str:
    W, H = 720, 338
    out = [T(16, 23, "STACK ↔ EVIDENCE", k.acc, 12.5, weight=700, ls=1.2)
           + T(16 + width("STACK ↔ EVIDENCE", 12.5, 1.2) + 10, 23, "every line is a repo that uses it", k.dim, 10)
           + T(W - 16, 23, "cycling through projects", k.dim, 9.5, "end") + L(12, 34, W - 12, 34, k.rule)]
    px, pw, ph = 290, 140, 20
    py0, pstep = 70, 27
    ppos = {p: py0 + i * pstep for i, p in enumerate(PROJECTS)}

    def side(groups, left: bool):
        pos, y = [], 56
        for head, items in groups:
            out.append(T(206 if left else 514, y, head, k.dim, 8, "end" if left else None, 700, 1))
            y += 16
            for name, uses in items:
                pos.append((name, uses, y))
                y += 22
            y += 6
        return pos

    lpos, rpos = side(LEFT, True), side(RIGHT, False)
    base, hi = [], {p: [] for p in PROJECTS}

    def edge(x1, y1, x2, y2):
        mx_ = (x1 + x2) / 2
        return f"M{x1} {y1}C{mx_} {y1} {mx_} {y2} {x2} {y2}"

    for pos, left in ((lpos, True), (rpos, False)):
        for name, uses, y in pos:
            dot_x = 214 if left else 506
            lab = T(204 if left else 516, y + 3.5, name, k.ink, 10, "end" if left else None, 700)
            cnt = T(24 if left else W - 24, y + 3.5, f"{len(uses)}×", k.dim, 9, None if left else "end")
            base.append(lab + cnt + C(dot_x, y, 2.6, fill=k.panel, stroke=k.faint))
            for p in uses:
                yp = ppos[p] + ph / 2
                d = edge(dot_x, y, px, yp) if left else edge(px + pw, yp, dot_x, y)
                base.append(P(d, k.faint, .9))
                hi[p].append(P(d, k.acc, 1.6) + C(dot_x, y, 3, fill=k.acc)
                             + T(204 if left else 516, y + 3.5, name, k.acc, 10, "end" if left else None, 700))
    out.append("".join(base))
    nodes = ""
    for p in PROJECTS:
        y = ppos[p]
        feat = p in FEATURED
        nodes += (R(px, y, pw, ph, fill=k.panel, stroke=k.acc2 if feat else k.faint, rx=4)
                  + T(px + pw / 2, y + 13.5, p, k.ink if feat else k.dim, 9.2 if len(p) > 16 else 9.8, "middle",
                      700 if feat else None))
    out.append(nodes)
    cycle = 1500.0 * len(PROJECTS)
    win = 100 / len(PROJECTS)
    groups = []
    for i, p in enumerate(PROJECTS):
        y = ppos[p]
        body = "".join(hi[p]) + R(px - 1, y - 1, pw + 2, ph + 2, fill="none", stroke=k.acc, sw=1.8, rx=5)
        body += T(px + pw / 2, y + 13.5, p, k.acc, 9.2 if len(p) > 16 else 9.8, "middle", 800)
        delay = -((len(PROJECTS) - i) % len(PROJECTS)) * cycle / len(PROJECTS)
        groups.append(G(body, cls="hl", style=f"animation-delay:{delay:.0f}ms"))
    out.append(G("".join(groups), filter="url(#glow)"))
    out.append(T(W / 2, H - 12, "featured systems outlined · counts = repos using the skill", k.dim, 8.6, "middle"))
    style = (f".hl{{opacity:0;animation:hl {cycle:.0f}ms linear infinite}}"
             f"@keyframes hl{{0%{{opacity:0}}{win * .12:.2f}%{{opacity:1}}{win * .88:.2f}%{{opacity:1}}"
             f"{win:.2f}%,100%{{opacity:0}}}}")
    pairs = []
    for groups_ in (LEFT, RIGHT):
        for _, items in groups_:
            for name, uses in items:
                pairs.append(f"{name}: {', '.join(uses)}")
    title = "Skills mapped to the repositories that use them. " + "; ".join(pairs) + "."
    return doc(W, H, k, title, "".join(out), style)


# ── sheet: telemetry ────────────────────────────────────────────────────────

def telemetry(k: Ink, s: dict) -> str:
    W, H = 720, 304
    lc, g = s["leetcode"], s["github"]
    as_of = lc_as_of(lc)
    out = [T(16, 23, "TELEMETRY", k.acc, 12.5, weight=700, ls=1.2)
           + T(16 + width("TELEMETRY", 12.5, 1.2) + 10, 23, f"leetcode/{LC_USER} · github/{GH_USER}", k.dim, 10)
           + T(W - 16, 23, f"redrawn daily · leetcode data to {as_of}", k.dim, 9.5, "end")
           + L(12, 34, W - 12, 34, k.rule)]
    css = []
    # panel A: solved
    out.append(T(16, 58, "LEETCODE · SOLVED", k.dim, 8, weight=700, ls=1))
    out.append(T(16, 100, str(lc["total"]), k.acc, 40, weight=800, cls="big"))
    out.append(T(16 + width(str(lc["total"]), 40) + 8, 100, "problems", k.dim, 10))
    for i, (lab, key) in enumerate((("easy", "easy"), ("medium", "medium"), ("hard", "hard"))):
        y = 124 + i * 20
        frac = lc[key] / max(1, lc["total"])
        out.append(T(16, y + 4, lab, k.dim, 9) + R(70, y - 3, 130, 6, fill=k.rule, rx=3)
                   + R(70, y - 3, max(3, 130 * frac), 6, fill=k.acc, rx=3, cls="bar",
                       style=f"animation-delay:{300 + i * 160}ms")
                   + T(236, y + 4, lc[key], k.ink, 9.5, "end", 700))
    langs = " · ".join(f"{n} {c}" for n, c in lc["languages"][:3])
    out.append(T(16, 196, langs, k.dim, 8.8))
    out.append(L(252, 48, 252, 204, k.rule))
    # panel B: 90-day heatmap
    end = dt.date.fromisoformat(as_of)
    first = end - dt.timedelta(days=90)
    first -= dt.timedelta(days=first.weekday())
    days, d = [], first
    while d <= end:
        days.append((d, lc["calendar"].get(d.isoformat(), 0)))
        d += dt.timedelta(days=1)
    window = [n for dd, n in days if dd > end - dt.timedelta(days=90)]
    peak = max(window + [1])
    hx, hy, pitch, sz = 300, 66, 19, 15
    out.append(T(268, 58, "LAST 90 DAYS", k.dim, 8, weight=700, ls=1))
    for r_, lab in ((0, "mon"), (2, "wed"), (4, "fri"), (6, "sun")):
        out.append(T(292, hy + r_ * pitch + 11, lab, k.dim, 8, "end"))
    cells, months = [], {}
    for dd, n in days:
        col, row = (dd - first).days // 7, dd.weekday()
        x, y = hx + col * pitch, hy + row * pitch
        months.setdefault((dd.year, dd.month), x)
        inside = dd > end - dt.timedelta(days=90)
        level = 0 if not n or not inside else min(4, 1 + int(3.999 * n / peak))
        op = [1, .35, .55, .78, 1][level]
        fill = k.rule if level == 0 else k.acc
        cells.append(R(x, y, sz, sz, fill=fill, rx=3, fill_opacity=op if inside else .35, cls="hm",
                       style=f"animation-delay:{200 + col * 70}ms"))
    out.append("".join(cells))
    cols = (days[-1][0] - first).days // 7 + 1
    for (yy, mm), x in months.items():
        if x <= hx + (cols - 1) * pitch:
            out.append(T(x, hy + 7 * pitch + 10, dt.date(yy, mm, 1).strftime("%b").lower(), k.dim, 8))
    out.append(R(hx - 3, hy - 3, 4, 7 * pitch + 2, fill=k.acc, opacity=.5, cls="scan",
                 style=f"--d:{cols * pitch}px"))
    total90 = sum(window)
    active90 = sum(1 for n in window if n)
    sx = hx + cols * pitch + 18
    stats = [("SUBMISSIONS · 90D", str(total90)), ("ACTIVE DAYS · 90D", str(active90)),
             (f"BEST STREAK · {lc['year']}", f"{lc['max_streak']} days"), (f"ACTIVE DAYS · {lc['year']}", str(lc["active_days"]))]
    for i, (lab, val) in enumerate(stats):
        y = 66 + i * 36
        out.append(T(sx, y + 6, lab, k.dim, 7.6, weight=700, ls=.6) + T(sx, y + 24, val, k.ink, 14, weight=800))
    # strip C: github
    out.append(L(12, 216, W - 12, 216, k.rule))
    out.append(T(16, 236, "GITHUB", k.dim, 8, weight=700, ls=1))
    lt = g["latest"]
    msg = lt["message"] if len(lt["message"]) <= 44 else lt["message"][:43] + "…"
    out.append(T(16, 256, f"{g['public_repos']} public repos", k.ink, 10, weight=700)
               + T(16, 274, f"latest: {lt['repo']}@{lt['sha']} · {lt['date']}", k.acc, 9)
               + T(16, 290, msg, k.dim, 8.6))
    gend = dt.date.fromisoformat(g.get("as_of", as_of))
    gstart = gend - dt.timedelta(days=365)
    ax0, ax1, ay = 330, 700, 270
    span = (gend - gstart).days

    def ax(day: dt.date) -> float:
        return ax0 + (ax1 - ax0) * (day - gstart).days / span

    out.append(T(ax0, 236, "LAST PUSH PER REPO · 12 MONTHS", k.dim, 8, weight=700, ls=1))
    out.append(L(ax0, ay, ax1, ay, k.faint))
    m = dt.date(gstart.year, gstart.month, 1)
    while m <= gend:
        if m >= gstart:
            out.append(L(ax(m), ay - 3, ax(m), ay + 3, k.faint) + T(ax(m) + 2, ay + 16, m.strftime("%b").lower()[:1], k.dim, 7.5))
        m = dt.date(m.year + (m.month == 12), m.month % 12 + 1, 1)
    short = {"REVORA": "revora", "DailyFlow": "dailyflow", "A_star": "a*", "3D-Shearing": "3d"}
    placed = []
    for r in sorted(g["repos"], key=lambda r: (r["name"] in FEATURED, r["pushed_at"])):
        if r["name"] == GH_USER:
            continue
        day = dt.date.fromisoformat(r["pushed_at"])
        if day < gstart:
            continue
        x = ax(day)
        feat = r["name"] in FEATURED
        out.append(C(x, ay, 4.2 if feat else 2.8, fill=k.acc if feat else k.panel, stroke=k.acc if feat else k.dim,
                     sw=1, cls="pop", style=f"animation-delay:{600 + len(placed) * 90}ms"))
        placed.append(x)
        if feat:
            lift = 12 if sum(1 for p in placed[:-1] if abs(p - x) < 34) % 2 == 0 else 24
            out.append(L(x, ay - 5, x, ay - lift + 4, k.acc, .8) + T(x, ay - lift, short[r["name"]], k.acc, 8.6,
                                                                       "middle", 700))
    style = (".bar{transform-box:fill-box;transform-origin:left;animation:grow 900ms ease-out both}"
             "@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}"
             ".hm{animation:on 500ms ease-out both}"
             ".pop{transform-box:fill-box;transform-origin:center;animation:pop 500ms ease-out both}"
             "@keyframes pop{from{transform:scale(0)}to{transform:scale(1)}}"
             ".scan{animation:scan 5s linear 1.4s infinite both;opacity:0}"
             "@keyframes scan{0%{transform:translateX(0);opacity:0}5%{opacity:.5}95%{opacity:.5}"
             "100%{transform:translateX(var(--d));opacity:0}}")
    title = (f"Telemetry. LeetCode {LC_USER}: {lc['total']} problems solved ({lc['easy']} easy, {lc['medium']} medium, "
             f"{lc['hard']} hard); languages {langs}; last 90 days to {as_of}: {total90} submissions on {active90} "
             f"active days; best {lc['year']} streak {lc['max_streak']} days, {lc['active_days']} active days in "
             f"{lc['year']}. GitHub {GH_USER}: {g['public_repos']} public repos; latest commit {lt['sha']} in "
             f"{lt['repo']} on {lt['date']}.")
    return doc(W, H, k, title, "".join(out), style)


# ── sheet: footer ───────────────────────────────────────────────────────────

def footer(k: Ink, s: dict) -> str:
    W, H = 720, 62
    size = 11.5
    cw = CW * size
    body = (T(18, 26, "tushar@srm:~$", k.acc2, size, weight=700) + T(18 + 14 * cw, 26, "exit", k.ink, size, weight=700)
            + T(18, 46, f"logout · every graphic on this page is drawn by tools/draw.py from live data · rev "
                        f"{dt.date.today().isoformat()}", k.dim, 9.5)
            + R(18 + 19 * cw, 26 - size + 1, cw, size + 2, fill=k.acc, style="animation:blink 1.1s steps(1) infinite"))
    return doc(W, H, k, "End of profile: every graphic on this page is drawn by tools/draw.py from live data.", body)


SHEETS = {"hero": hero, "revora": revora, "dailyflow": dailyflow, "astar": astar, "shearing": shearing,
          "stack": stackmap, "telemetry": telemetry, "footer": footer}


def readme_summary(s: dict) -> str:
    lc, g = s["leetcode"], s["github"]
    lt = g["latest"]
    langs = ", ".join(f"{n} {c}" for n, c in lc["languages"][:3])
    return (f"<sub>LeetCode: <b>{lc['total']}</b> solved ({lc['easy']} easy · {lc['medium']} medium · {lc['hard']} hard)"
            f" · {langs} · best {lc['year']} streak {lc['max_streak']} days · data to {lc_as_of(lc)}"
            f" &nbsp;|&nbsp; GitHub: {g['public_repos']} public repos · latest commit <code>{lt['sha']}</code> in "
            f"{lt['repo']} on {lt['date']}</sub>")


def main() -> None:
    state = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}
    state.pop("revora", None)  # superseded by the github block
    today = dt.datetime.now(dt.timezone.utc).date().isoformat()
    for key, fetch in (("leetcode", fetch_leetcode), ("github", fetch_github)):
        if "--offline" in sys.argv:
            break
        try:
            state[key] = {**fetch(), "as_of": today}
        except Exception as exc:  # network, rate limit, schema drift
            print(f"warn: {key}: {exc!r} - keeping last saved data", file=sys.stderr)
    for key in ("leetcode", "github"):
        if key not in state:
            sys.exit(f"no saved data for {key}; refusing to draw")
    STATE.parent.mkdir(exist_ok=True)
    STATE.write_text(json.dumps(state, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    for theme, ink in INKS.items():
        (OUT / theme).mkdir(parents=True, exist_ok=True)
        for name, draw in SHEETS.items():
            (OUT / theme / f"{name}.svg").write_text(draw(ink, state), encoding="utf-8")
    if README.exists():
        text = README.read_text(encoding="utf-8")
        new = re.sub(r"(<!-- telemetry:start -->).*?(<!-- telemetry:end -->)",
                     lambda m_: f"{m_.group(1)}\n{readme_summary(state)}\n{m_.group(2)}", text, flags=re.S)
        if new != text:
            README.write_text(new, encoding="utf-8")
    print(f"drew {len(SHEETS)} sheets x {len(INKS)} themes")


if __name__ == "__main__":
    main()
