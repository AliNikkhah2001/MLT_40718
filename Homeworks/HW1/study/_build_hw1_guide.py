#!/usr/bin/env python3
"""Generate hw1-theory-guide.html (minimal academic layout)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from _parts import topics_html, problems_html  # noqa: E402

OUT = HERE / "hw1-theory-guide.html"

HEAD = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>MLT HW1 · Theory Guide</title>
<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&family=Source+Serif+4:opsz,wght@8..60,500;8..60,650;8..60,700&family=IBM+Plex+Mono:wght@500&display=swap" rel="stylesheet"/>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css"/>
<link rel="stylesheet" href="assets/hw-guide.css"/>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"
  onload="renderMathInElement(document.body,{delimiters:[
    {left:'$$',right:'$$',display:true},
    {left:'$',right:'$',display:false}
  ], throwOnError:false});"></script>
</head>
<body>
<div class="wrap">
<header class="hero">
  <h1>Machine Learning Theory · Homework 1</h1>
  <div class="meta">
    Sharif University of Technology · CE · Fall 1405 · Dr.&nbsp;Najafi<br/>
    Theory sheet · 100 pts + 20 bonus · notes: <code>Content/part1-lesson.pdf</code>
  </div>
</header>

<div class="toolbar">
  <button type="button" id="btn-open-q">Expand questions</button>
  <button type="button" id="btn-open-a">Expand solutions</button>
  <button type="button" id="btn-close-all">Collapse all</button>
</div>

<div class="legend">
  <div><span class="swatch sw-q"></span>Question (collapsible)</div>
  <div><span class="swatch sw-a"></span>Solution (collapsible)</div>
  <div><span class="swatch sw-def"></span>Definition</div>
  <div><span class="swatch sw-thm"></span>Theorem</div>
  <div><span class="swatch sw-lem"></span>Lemma / fact</div>
  <div><span class="swatch sw-ex"></span>Concept / technique</div>
</div>

<nav class="toc">
  <h2>Contents</h2>
  <ol>
    <li><a href="#overview">Overview &amp; prerequisites</a></li>
    <li><a href="#topics">Topic library</a></li>
    <li><a href="#p1">Problem 1 — Glivenko–Cantelli</a></li>
    <li><a href="#p2">Problem 2 — Median of means</a></li>
    <li><a href="#p3">Problem 3 — Infinite coins</a></li>
    <li><a href="#p4">Problem 4 — Graph coloring</a></li>
    <li><a href="#p5">Problem 5 — Peaks (bonus)</a></li>
    <li><a href="#p6">Problem 6 — Amplification</a></li>
    <li><a href="#p7">Problem 7 — Balanced cuts</a></li>
  </ol>
</nav>

<section id="overview" class="anchor-target">
  <h2>Overview</h2>
  <div class="grid-2">
    <div class="card">
      <h3>Course spine</h3>
      <p>Part&nbsp;1 notes build: <em>risk → empirical risk → concentration → uniform convergence → ERM</em>.</p>
      <p class="muted">Primary text: Mohri, Rostamizadeh, Talwalkar — <em>Foundations of Machine Learning</em>. Study map also cites Shalev-Shwartz &amp; Ben-David and Wainwright.</p>
    </div>
    <div class="card">
      <h3>HW1 drills</h3>
      <div class="pill-row">
        <span class="pill">probability spaces</span>
        <span class="pill">Borel–Cantelli I</span>
        <span class="pill">Hoeffding / McDiarmid</span>
        <span class="pill">Glivenko–Cantelli</span>
        <span class="pill">median of means</span>
        <span class="pill">pointwise vs uniform</span>
      </div>
      <p class="muted" style="margin-top:.6rem">No coding part in <code>MLT_HW1.pdf</code>.</p>
    </div>
  </div>

  <h3 style="margin-top:1.4rem">Question → topic map</h3>
  <table class="map">
    <thead><tr><th>Q</th><th>Theme</th><th>Need</th><th>Lesson</th></tr></thead>
    <tbody>
      <tr><td>1</td><td>Empirical CDF → GC</td><td>axioms, continuity, BC I, McDiarmid, discretization</td><td>Ch.&nbsp;2,4–6</td></tr>
      <tr><td>2</td><td>Median of means</td><td>Chebyshev, Bernoulli, Hoeffding</td><td>Ch.&nbsp;3–4</td></tr>
      <tr><td>3</td><td>Infinite coins</td><td>pointwise vs uniform</td><td>Ch.&nbsp;2,4–5</td></tr>
      <tr><td>4</td><td>$\chi(G(n,p))$</td><td>vertex exposure, McDiarmid</td><td>Ch.&nbsp;4</td></tr>
      <tr><td>5</td><td>Peaks</td><td>bounded differences, BC</td><td>Ch.&nbsp;4–5</td></tr>
      <tr><td>6</td><td>Majority amplification</td><td>Hoeffding + invert</td><td>Ch.&nbsp;4</td></tr>
      <tr><td>7</td><td>Cut densities</td><td>union bound, nested BC</td><td>Ch.&nbsp;4–5</td></tr>
    </tbody>
  </table>

  <article class="teach ex" style="margin-top:1rem">
    <header><span class="kind">Prerequisites</span><h3>From the notes’ “before you start”</h3></header>
    <div class="body">
      <ul>
        <li>Calculus: limits, series.</li>
        <li>Basic probability: events, r.v.s, expectation, independence.</li>
        <li>$\sigma$-algebras at the level of Ch.&nbsp;2.</li>
        <li>Helpful for Q4–Q7: chromatic number, cut size.</li>
      </ul>
    </div>
  </article>
</section>
'''

FOOT = r'''
<footer>
  MLT 40718 HW1 · Sources: <code>Content/part1-lesson.pdf</code> (Ch.&nbsp;2–6),
  Mohri FML, Shalev-Shwartz &amp; Ben-David UML, Wainwright HDS ·
  Template: <a href="mlt-hw-template.html">mlt-hw-template.html</a>
</footer>
</div>
<script>
(function(){
  function setAll(sel, open){
    document.querySelectorAll(sel).forEach(function(d){ d.open = open; });
  }
  document.getElementById('btn-open-q').onclick=function(){ setAll('details.qa.q', true); };
  document.getElementById('btn-open-a').onclick=function(){ setAll('details.qa.a', true); };
  document.getElementById('btn-close-all').onclick=function(){ setAll('details.qa', false); };
  if(location.hash){
    var el=document.getElementById(location.hash.slice(1));
    if(el && el.tagName==='DETAILS'){ el.open=true; el.scrollIntoView({block:'start'}); }
  }
})();
</script>
</body>
</html>
'''

html = HEAD + topics_html + problems_html() + FOOT
OUT.write_text(html)
print("wrote", OUT, OUT.stat().st_size, "bytes")
