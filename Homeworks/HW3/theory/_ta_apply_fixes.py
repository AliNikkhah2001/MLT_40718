#!/usr/bin/env python3
"""Apply the TA-audit (2026-12-11) fixes to the HW3 data files, then sync the payload sources.

Reads the live walkthrough_data / hints_data / handwrite_data, merges the FIX dicts from
_ta_fix_p1p2.py, _ta_fix_p3p4.py, _ta_fix_p5p6.py, writes the three data files back and
re-writes _hw3_theory_payload.py / _hw3_hints_overrides.py so all sources agree
(the old payload had drifted behind the hand-patched live data).
Idempotent: re-running just re-applies the same replacements.
"""
from __future__ import annotations

import pprint
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import hints_data
import handwrite_data
import walkthrough_data

from _build_theory_data import _emit_handwrite, _emit_hints, _emit_walkthrough
import _ta_fix_p1p2, _ta_fix_p3p4, _ta_fix_p5p6

FIX = {}
for mod in (_ta_fix_p1p2, _ta_fix_p3p4, _ta_fix_p5p6):
    FIX.update(mod.FIX)

PROBLEMS = walkthrough_data.PROBLEMS
HINTS = dict(hints_data.HINTS)
OVERRIDES = dict(handwrite_data.OVERRIDES)

for prob in PROBLEMS:
    for part in prob["parts"]:
        key = (prob["num"], part["id"])
        fx = FIX.get(key, {})
        for fld in ("asking", "example", "corner", "final", "further", "title", "question"):
            if fld in fx:
                part[fld] = fx[fld]
        if "steps" in fx:
            part["steps"] = [dict(text=s["text"].strip(), why=s.get("why", "").strip()) for s in fx["steps"]]
        if "hint" in fx:
            h = dict(HINTS.get(key, {}))
            h.update(fx["hint"])
            HINTS[key] = h
        if "hw" in fx:
            ov = {"steps": fx["hw"]["steps"]}
            if "final" in fx["hw"]:
                ov["final"] = fx["hw"]["final"]
            OVERRIDES[key] = ov
        # generic typo fixes
        for st in part["steps"]:
            st["text"] = st["text"].replace("linearily", "linearity")
            if st.get("why"):
                st["why"] = st["why"].replace("linearily", "linearity")
        if "further" not in part:
            raise SystemExit(f"missing further for {key}")
        if key not in OVERRIDES:
            raise SystemExit(f"missing handwrite override for {key}")

# strip stray markdown asterisks (HTML/TeX do not render them; the md would show *emphasis*)
import re
_AST = re.compile(r"(?<![\w\\$*])\*([^*\s][^*$]*?)\*(?![\w*])")


def _deast(x):
    if isinstance(x, str):
        x = x.replace("\\'", "'")
        x = re.sub(r"\*\*([^*]+)\*\*", r"\1", x)
        return _AST.sub(r"\1", x)
    if isinstance(x, list):
        return [_deast(i) for i in x]
    if isinstance(x, dict):
        return {k: _deast(v) for k, v in x.items()}
    return x


PROBLEMS[:] = _deast(PROBLEMS)
HINTS = _deast(HINTS)
OVERRIDES = _deast(OVERRIDES)

_emit_walkthrough(ROOT / "walkthrough_data.py", PROBLEMS)
_emit_hints(ROOT / "hints_data.py", HINTS)
_emit_handwrite(ROOT / "handwrite_data.py", OVERRIDES)

# payload sources (so _build_theory_data.py reproduces exactly the live data)
(ROOT / "_hw3_theory_payload.py").write_text(
    '# -*- coding: utf-8 -*-\n"""Payload for HW3 theory data (imported by _build_theory_data.py).\n'
    'Re-synced 2026-12-11 from the audited live data."""\n\nPROBLEMS = '
    + pprint.pformat(PROBLEMS, width=100, sort_dicts=False) + "\n",
    encoding="utf-8",
)
(ROOT / "_hw3_hints_overrides.py").write_text(
    '# -*- coding: utf-8 -*-\n"""Hints + handwriting overrides for HW3 (merged into emitted data files).\n'
    'Re-synced 2026-12-11 from the audited live data."""\n\nHINTS = '
    + pprint.pformat(HINTS, width=100, sort_dicts=False) + "\n\nOVERRIDES = "
    + pprint.pformat(OVERRIDES, width=100, sort_dicts=False) + "\n",
    encoding="utf-8",
)
print("applied", len(FIX), "part fixes")
