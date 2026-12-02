#!/usr/bin/env python3
"""Topic-specific density + glossary patches for failed MLT modules 00–05, 10–11.

NOT the banned Slow-down/Self-check padder. Loads unique Master's prose from
``_unique_expand.json`` (keyed by module, slide_id). Also strips residual stock
pads from every module JSON so the fingerprint cannot remain. Safe to re-run.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from _walkthrough_helpers import box, sanitize_html

ROOT = Path(__file__).resolve().parent
MOD = ROOT.parents[0] / "content" / "modules"
DATA = ROOT / "_unique_expand.json"
FINGER = "Slow down / re-read"
MARKER = "<!--unique-density-->"

FAILED8 = [
    "00-welcome",
    "01-calculus",
    "02-linalg",
    "03-convex",
    "04-probability",
    "05-convergence",
    "10-hw-apps",
    "11-bridge",
]
ALL = FAILED8 + ["06-concentration", "07-learning", "08-glivenko", "09-mom"]


def words(html: str) -> int:
    # Strip math BEFORE tags so inequalities like $<\infty$ do not look like HTML.
    text = re.sub(r"\$\$.*?\$\$", " ", html, flags=re.S)
    text = re.sub(r"\$[^$]+\$", " ", text)
    text = re.sub(r"<[^>]+>", " ", text)
    return len(re.findall(r"[A-Za-z]{2,}", text))


def is_truly_rich(html: str) -> bool:
    h = html.lower()
    return (
        '<pre class="playground"' in h
        or "<svg" in h
        or 'canvas class="plot"' in h
        or "<video" in h
        or "<img " in h
        or "data-quiz" in h
    )


def strip_stock_pads(html: str) -> str:
    pat = re.compile(
        r'\n?<div class="box (?:think|practice)"><span class="label">'
        r"(?:Slow down / re-read|Self-check)</span>.*?</div>",
        re.S,
    )
    return pat.sub("", html)


def load_expand() -> dict[tuple[str, str], str]:
    rows = json.loads(DATA.read_text(encoding="utf-8"))
    out: dict[tuple[str, str], str] = {}
    for row in rows:
        out[(row["mid"], row["sid"])] = box(row["kind"], row["title"], row["body"])
    return out


def apply_module(mid: str, expand: dict[tuple[str, str], str], inject: bool) -> None:
    path = MOD / f"{mid}.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    for s in data["slides"]:
        html = strip_stock_pads(s["html"])
        if MARKER in html:
            html = html.split(MARKER)[0].rstrip()
        if inject:
            key = (mid, s["id"])
            if key in expand:
                html = sanitize_html(html.rstrip() + f"\n{MARKER}\n" + expand[key] + "\n")
            else:
                html = sanitize_html(html)
        else:
            html = sanitize_html(html)
        s["html"] = html
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def audit(mid: str) -> None:
    data = json.loads((MOD / f"{mid}.json").read_text(encoding="utf-8"))
    pads = sum(1 for s in data["slides"] if FINGER in s["html"])
    hard = []
    rich_thin = []
    for i, s in enumerate(data["slides"]):
        w = words(s["html"])
        r = is_truly_rich(s["html"])
        if w < 120 and not r:
            hard.append((i, s["id"], w))
        elif w < 40 and r:
            rich_thin.append((i, s["id"], w))
    print(f"{mid}: pads={pads} hard_short={hard} rich_thin={rich_thin}")


def main() -> None:
    if not DATA.is_file():
        print(f"missing {DATA}", file=sys.stderr)
        sys.exit(1)
    expand = load_expand()
    for mid in ALL:
        apply_module(mid, expand, inject=(mid in FAILED8))
    print("--- audit ---")
    for mid in ALL:
        audit(mid)
    hits = [p.name for p in sorted(MOD.glob("*.json")) if FINGER in p.read_text(encoding="utf-8")]
    if hits:
        print("FINGERPRINT REMAINS IN:", hits)
        sys.exit(1)
    print("OK: zero modules contain", repr(FINGER))


if __name__ == "__main__":
    main()
