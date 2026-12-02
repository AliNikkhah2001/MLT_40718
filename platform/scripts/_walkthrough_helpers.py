"""Helpers for Student Walkthrough module JSON."""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any


MOD_DIR = Path(__file__).resolve().parents[1] / "content" / "modules"


def sanitize_html(h: str) -> str:
    """Collapse mistaken ``{{`` / doubled backslash escapes from mixed f/raw strings.

    Protects already-correct ``\\{`` / ``\\}`` so subscript sets like
    ``1_{\\{X_i\\le t\\}}`` are not eaten by ``}}`` collapsing.
    """
    while True:
        new = re.sub(r"\\\\([a-zA-Z]+|[{}])", r"\\\1", h)
        if new == h:
            break
        h = new
    # Regular-string args often contain literal \{{ / \}} meaning a single set brace.
    while "\\{{" in h or "\\}}" in h:
        h = h.replace("\\{{", "\\{").replace("\\}}", "\\}")
    h = h.replace("\\{", "\0OB\0").replace("\\}", "\0CB\0")
    prev = None
    while prev != h:
        prev = h
        h = h.replace("{{", "{").replace("}}", "}")
    h = h.replace("\0OB\0", "\\{").replace("\0CB\0", "\\}")
    return h


def box(kind: str, title: str, body: str) -> str:
    return f'<div class="box {kind}"><span class="label">{title}</span>\n{body}\n</div>'


def slide(
    sid: str,
    title: str,
    html: str,
    *,
    kicker: str | None = None,
    refs: list[dict[str, str]] | None = None,
    quiz: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    out: dict[str, Any] = {
        "id": sid,
        "title": title,
        "html": "\n" + sanitize_html(html.strip()) + "\n",
    }
    if kicker:
        out["kicker"] = kicker
    if refs:
        out["refs"] = refs
    if quiz:
        out["quiz"] = quiz
    return out


def dump_module(
    *,
    mid: str,
    title: str,
    order: int,
    slides: list[dict[str, Any]],
) -> Path:
    path = MOD_DIR / f"{mid}.json"
    payload = {"id": mid, "title": title, "order": order, "slides": slides}
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return path


# Common refs
R_NAJAFI = {"id": "najafi-part1", "label": "Course Part 1 notes"}
R_HW1 = {"id": "hw1-theory-guide", "label": "HW1 theory guide"}
R_CONC = {"id": "concentration-intro", "label": "Concentration notes"}
R_UML = {"id": "shalev-uml", "label": "Shalev–Shwartz UML"}
R_MOHRI = {"id": "mohri-fml", "label": "Mohri FML"}
R_MOM = {"id": "lerasle-mom", "label": "Lerasle MoM notes"}
R_MIT_GC = {"id": "mit-18657-ps1", "label": "MIT 18.657 PS1"}
R_CALC_VID = {"type": "video", "id": "3b1b-essence-calc", "label": "3Blue1Brown calculus"}
R_LA_VID = {"type": "video", "id": "3b1b-essence-la", "label": "3Blue1Brown linear algebra"}
R_BOYD = {"type": "video", "id": "boyd-convex", "label": "Boyd EE364a"}
R_PROB_VID = {"type": "video", "id": "mit-ocw-prob", "label": "MIT 6.041 intro"}
R_LLN_VID = {"type": "video", "id": "statquest-lln", "label": "LLN intuition"}
R_CHERNOFF_VID = {"type": "video", "id": "mit-ocw-chernoff", "label": "Chernoff (MIT)"}
R_VERSH = {"id": "vershynin-hdp", "label": "Vershynin HDP"}
R_WAIN = {"id": "wainwright-hds", "label": "Wainwright HDS"}
