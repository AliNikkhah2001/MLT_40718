#!/usr/bin/env python3
"""Scaffold a new deck module and append it to content/manifest.json.

Usage:
  python3 scripts/new_module.py --id 12-vc --title "12 · VC dimension" \\
      --slides "Definition" "Shatter coefficients" "Sauer lemma"
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MOD_DIR = ROOT / "content" / "modules"
MANIFEST = ROOT / "content" / "manifest.json"


def slug(s: str) -> str:
    s = s.lower().strip()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-") or "slide"


def main() -> None:
    ap = argparse.ArgumentParser(description="Add a module to the MLT deck")
    ap.add_argument("--id", required=True, help="module id, e.g. 12-vc")
    ap.add_argument("--title", required=True, help="TOC title")
    ap.add_argument(
        "--slides",
        nargs="+",
        default=["Overview"],
        help="Initial slide titles",
    )
    ap.add_argument(
        "--order",
        type=int,
        default=None,
        help="Sort order (default: after last module)",
    )
    args = ap.parse_args()

    MOD_DIR.mkdir(parents=True, exist_ok=True)
    path = MOD_DIR / f"{args.id}.json"
    if path.exists():
        raise SystemExit(f"Module already exists: {path}")

    man = json.loads(MANIFEST.read_text())
    order = args.order
    if order is None:
        orders = []
        for m in man["modules"]:
            data = json.loads((MOD_DIR / m["file"]).read_text())
            orders.append(data.get("order", 0))
        order = (max(orders) + 1) if orders else 0

    slides = []
    for title in args.slides:
        slides.append(
            {
                "id": slug(title),
                "title": title,
                "kicker": "Edit this slide in content/modules/" + f"{args.id}.json",
                "html": (
                    "<p>Write teaching content here. Use KaTeX: "
                    "$\\mathbb{E}X$ or $$\\mathbb{P}(A)\\le\\varepsilon.$$</p>\n"
                    '<div class="box def"><span class="label">Definition</span>\n'
                    "Replace with the formal statement.\n</div>\n"
                ),
                "refs": [{"id": "najafi-part1", "label": "Course notes"}],
            }
        )

    data = {"id": args.id, "title": args.title, "order": order, "slides": slides}
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")

    man["modules"].append(
        {"id": args.id, "file": f"{args.id}.json", "title": args.title}
    )
    # Keep manifest ordered by module.order
    decorated = []
    for m in man["modules"]:
        d = json.loads((MOD_DIR / m["file"]).read_text())
        decorated.append((d.get("order", 0), m))
    decorated.sort(key=lambda t: t[0])
    man["modules"] = [m for _, m in decorated]
    MANIFEST.write_text(json.dumps(man, indent=2) + "\n")
    print(f"Created {path.relative_to(ROOT)}")
    print(f"Updated {MANIFEST.relative_to(ROOT)}")
    print("Reload http://127.0.0.1:8765/ to see the new module.")


if __name__ == "__main__":
    main()
