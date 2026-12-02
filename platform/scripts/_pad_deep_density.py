#!/usr/bin/env python3
"""DEPRECATED — do not run.

Historically this script appended unique expansions for modules 06–09, then a
**generic** “Slow down / re-read” / “Self-check” pad on every remaining short
non-rich slide. That generic injector is banned by the verdict audit
(walkthrough_voice fail: copy-paste two-hop-map boilerplate).

Density must now live inside each ``_deep_*.py`` generator as topic-specific
Master’s prose. This file is kept only as a no-op stub so accidental imports
or ``python _pad_deep_density.py`` cannot reintroduce the fingerprint.
"""
from __future__ import annotations

import sys


FINGERPRINT = "Slow down / re-read"


def main() -> None:
    print(
        "_pad_deep_density.py is disabled.\n"
        f"Refusing to inject '{FINGERPRINT}' / Self-check pads.\n"
        "Edit platform/scripts/_deep_<module>.py and regenerate instead.",
        file=sys.stderr,
    )
    sys.exit(2)


if __name__ == "__main__":
    main()
