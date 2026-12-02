#!/usr/bin/env python3
"""Emit HW1 walkthrough markdown, LaTeX, and HTML from walkthrough_data."""
from __future__ import annotations

import html
import re
from pathlib import Path

from walkthrough_data import COURSE, HW, INTRO, PROBLEMS, TERM

ROOT = Path(__file__).resolve().parent
HW1 = ROOT.parent
OUT_MD = ROOT / "solutions-walkthrough.md"
OUT_TEX = ROOT / "hw1-theory-qa.tex"
OUT_HTML = HW1 / "theory-solutions.html"


def esc_html(s: str) -> str:
    return html.escape(s, quote=False)


def md_inline(s: str) -> str:
    return s


def tex_escape_text(s: str) -> str:
    """Light escape for prose already mostly LaTeX-safe."""
    return s


def why_md(s: str) -> str:
    return f"\n\n*{s}*\n"


def why_tex(s: str) -> str:
    return f"\\why{{{s}}}\n"


def why_html(s: str) -> str:
    return f'<p class="why">{s}</p>\n'


def render_body_md(part: dict) -> str:
    lines = []
    lines.append(f"*What is this asking?* {part['asking']}\n")
    lines.append(f"**Warm-up.** {part['example']}\n")
    for i, step in enumerate(part["steps"], 1):
        text = step["text"]
        lines.append(f"**Step {i}.** {text}")
        if step.get("why"):
            lines.append(why_md(step["why"]))
        else:
            lines.append("")
    lines.append(f"**Corner case.** {part['corner']}\n")
    lines.append(f"**Putting it together.** {part['final']}\n")
    return "\n".join(lines)


def render_body_tex(part: dict) -> str:
    chunks = []
    chunks.append("\\begin{thinkbox}\n" + part["asking"] + "\n\\end{thinkbox}\n")
    chunks.append("\\begin{exbox}\n" + part["example"] + "\n\\end{exbox}\n")
    for i, step in enumerate(part["steps"], 1):
        chunks.append(f"\\stephead{{Step {i}}} {step['text']}\n")
        if step.get("why"):
            chunks.append(why_tex(step["why"]))
    chunks.append("\\begin{cornerbox}\n" + part["corner"] + "\n\\end{cornerbox}\n")
    chunks.append("\\finalans{" + part["final"] + "}\n")
    return "\n".join(chunks)


def render_body_html(part: dict) -> str:
    chunks = []
    chunks.append(f'<div class="think">{part["asking"]}</div>\n')
    chunks.append(f'<div class="example">{part["example"]}</div>\n')
    for i, step in enumerate(part["steps"], 1):
        chunks.append('<div class="step">\n')
        chunks.append(f'<span class="step-title">Step {i}.</span>\n')
        chunks.append(f'<p>{step["text"]}</p>\n')
        if step.get("why"):
            chunks.append(why_html(step["why"]))
        chunks.append("</div>\n")
    chunks.append(f'<div class="corner">{part["corner"]}</div>\n')
    chunks.append(f'<div class="final">{part["final"]}</div>\n')
    return "".join(chunks)


def emit_md() -> str:
    out = []
    out.append(f"# {COURSE} — {HW} detailed walkthrough\n")
    out.append(f"*{TERM}*\n")
    out.append(INTRO + "\n")
    for prob in PROBLEMS:
        out.append(f"\n---\n\n## Problem {prob['num']}. {prob['title']} ({prob['points']})\n")
        if prob.get("setup"):
            out.append(prob["setup"] + "\n")
        for part in prob["parts"]:
            out.append(f"\n### ({part['id']}) {part['title']}\n")
            out.append(f"\n**Question.** {part['question']}\n")
            out.append("\n" + render_body_md(part))
    out.append("\n")
    return "\n".join(out)


def texify(s: str) -> str:
    return (
        s.replace("\u2014", "---")
        .replace("\u2013", "--")
        .replace("\u201c", "``")
        .replace("\u201d", "''")
        .replace("\u2018", "`")
        .replace("\u2019", "'")
    )


def emit_tex() -> str:
    out = []
    out.append(r"\documentclass[11pt,a4paper]{article}")
    out.append(r"\input{../../../../_shared/latex/student-walkthrough-preamble}")
    out.append(r"\usepackage{amsmath,amssymb,mathtools}")
    out.append(r"\newcommand{\R}{\mathbb{R}}")
    out.append(r"\newcommand{\E}{\mathbb{E}}")
    out.append(r"\newcommand{\Prb}{\mathbb{P}}")
    out.append(r"\newcommand{\Ind}{\mathbf{1}}")
    out.append(r"\newcommand{\eps}{\varepsilon}")
    out.append(r"\newcommand{\Var}{\mathrm{Var}}")
    out.append(rf"\title{{{HW}\\[0.35em]\large {COURSE}}}")
    out.append(r"\author{Detailed student walkthrough (theory)}")
    out.append(rf"\date{{{TERM}}}")
    out.append(r"\begin{document}")
    out.append(r"\maketitle")
    out.append(r"\noindent " + texify(INTRO))
    out.append("")
    for prob in PROBLEMS:
        out.append(
            rf"\section{{Problem {prob['num']}. {texify(prob['title'])} ({prob['points']})}}"
        )
        if prob.get("setup"):
            out.append(texify(prob["setup"]))
            out.append("")
        for part in prob["parts"]:
            out.append(rf"\subsection{{({part['id']}) {texify(part['title'])}}}")
            out.append(r"\begin{hwqbox}")
            out.append(texify(part["question"]))
            out.append(r"\end{hwqbox}")
            out.append(r"\begin{hwsolbox}")
            out.append(texify(render_body_tex(part)))
            out.append(r"\end{hwsolbox}")
            out.append("")
    out.append(r"\end{document}")
    out.append("")
    return "\n".join(out)


def emit_html() -> str:
    toc = []
    body = []
    for prob in PROBLEMS:
        toc.append(
            f'<li><a href="#p{prob["num"]}">Problem {prob["num"]}. {prob["title"]}</a></li>'
        )
        body.append(f'<section id="p{prob["num"]}">')
        body.append(
            f'<h2>Problem {prob["num"]}. {prob["title"]} '
            f'<span style="color:var(--muted);font-weight:400">({prob["points"]})</span></h2>'
        )
        if prob.get("setup"):
            body.append(f'<p class="lede">{prob["setup"]}</p>')
        for part in prob["parts"]:
            qid = f'q{prob["num"]}{part["id"]}'
            body.append(
                f'<details class="qa q" id="{qid}" open>\n'
                f'  <summary><span class="kind">Question</span>'
                f'<span class="summary-title">{prob["num"]}.({part["id"]}) · {part["title"]}</span></summary>\n'
                f'  <div class="qa-body"><p>{part["question"]}</p></div>\n'
                f"</details>"
            )
            body.append(
                f'<details class="qa a" id="{qid}-sol">\n'
                f'  <summary><span class="kind">Solution</span>'
                f'<span class="summary-title">{prob["num"]}.({part["id"]}) · walkthrough</span></summary>\n'
                f'  <div class="qa-body">\n{render_body_html(part)}  </div>\n'
                f"</details>"
            )
        body.append("</section>")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{HW} — Detailed walkthrough · {COURSE}</title>
<link rel="stylesheet" href="../assets/student-theory.css">
<script>
  window.MathJax = {{
    tex: {{
      inlineMath: [['$', '$'], ['\\\\(', '\\\\)']],
      displayMath: [['$$', '$$'], ['\\\\[', '\\\\]']],
      processEscapes: true
    }},
    options: {{ skipHtmlTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code'] }}
  }};
</script>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>
</head>
<body class="theory-hw">
<div class="wrap">
  <nav class="site" aria-label="Site">
    <a href="../">Course</a>
    <a href="../Homeworks/">Homeworks</a>
    <a href="./MLT_HW1.pdf">HW1 PDF</a>
    <a href="./study/hw1-theory-guide.html">Study guide</a>
    <a href="./theory-solutions.html" aria-current="page">Detailed walkthrough</a>
    <a href="./theory/hw1-theory-qa.pdf">Walkthrough PDF</a>
  </nav>
  <p class="crumb">{COURSE} · {HW}</p>
  <h1>Homework 1 — Detailed theory walkthrough</h1>
  <p class="lede">{INTRO}</p>
  <div class="meta-bar">
    <span>{TERM}</span>
    <span>Handout: <a href="./MLT_HW1.pdf">MLT_HW1.pdf</a></span>
    <span>Markdown: <a href="./theory/solutions-walkthrough.md">solutions-walkthrough.md</a></span>
    <span>LaTeX/PDF: <a href="./theory/hw1-theory-qa.tex">tex</a> · <a href="./theory/hw1-theory-qa.pdf">pdf</a></span>
  </div>
  <nav aria-label="Contents">
    <h2>Contents</h2>
    <ol>
      {''.join(toc)}
    </ol>
  </nav>
  {''.join(body)}
</div>
</body>
</html>
"""


def main() -> None:
    OUT_MD.write_text(emit_md(), encoding="utf-8")
    OUT_TEX.write_text(emit_tex(), encoding="utf-8")
    OUT_HTML.write_text(emit_html(), encoding="utf-8")
    print(f"Wrote {OUT_MD}")
    print(f"Wrote {OUT_TEX}")
    print(f"Wrote {OUT_HTML}")


if __name__ == "__main__":
    main()
