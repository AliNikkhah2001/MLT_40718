# MLT interactive theory deck

Full-viewport HTML slides teaching Part 1 prerequisites bottom-up through HW1
(calculus → linear algebra → convex preview → probability → concentration →
risk/ERM → Glivenko–Cantelli → median of means → HW applications).

## Student walkthrough standard

All modules follow the shared **Student Walkthrough** format:

- Spec: [`courses/_shared/student-walkthrough/README.md`](../../_shared/student-walkthrough/README.md)
- Course rule: [`AGENTS.md`](../../AGENTS.md) at the university repo root
- Voice: patient Master’s notes — Ask → warm-up → steps+*why* → origin → what-if → practice → HW1 sample → further
- CSS roles in `assets/css/deck.css`: `.box.think|example|practice|intuition|result|whatif|watch|corner|hwq|hwsol` (plus legacy `def|thm|ok`)

Regenerate expanded module JSON from the walkthrough writers (optional):

```bash
cd platform/scripts
python3 _expand_00_05.py && python3 _expand_06_11.py
```

Companion HW1 write-ups: `../Homeworks/HW1/theory-solutions.html` and
`../Homeworks/HW1/study/hw1-theory-guide.html`.

## Run locally

```bash
cd platform
./scripts/serve.sh          # serves course root; open /platform/
```

Open **http://127.0.0.1:8765/platform/** (not `file://`). The script serves the
course folder so chips can also open `Homeworks/HW1/study/…`.

### Controls

| Key / button | Action |
|---|---|
| `←` / Prev | Previous slide |
| `→` / Space / Next | Next slide |
| `T` / TOC | Toggle sidebar table of contents |
| `F` / Full | Browser fullscreen |
| Home / End | First / last slide |

## Layout

```
platform/
  index.html                 # shell
  assets/css/deck.css        # minimal academic theme
  assets/js/deck.js          # TOC, nav, KaTeX, plots, source chips
  content/manifest.json      # ordered module list
  content/modules/*.json     # slides (html + KaTeX + refs)
  sources/catalog.json       # PDFs + textbooks + videos
  sources/open/*.pdf         # downloaded open notes
  linked/hw1-study → …/Homeworks/HW1/study   # companion Q&A guide
  scripts/serve.sh
  scripts/new_module.py
```

## Add a topic

```bash
python3 scripts/new_module.py --id 12-vc --title "12 · VC dimension" \
  --slides "Definition" "Sauer lemma" "Sample complexity"
```

Edit `content/modules/12-vc.json`, then reload the browser. Reference sources by
`id` from `sources/catalog.json` (local PDFs open under `sources/open/`;
commercial books open as publisher/library links; videos open YouTube).

### Slide schema

```json
{
  "id": "slide-id",
  "title": "Slide title",
  "kicker": "Optional one-liner",
  "html": "<p>… KaTeX $x$ or $$…$$ …</p>",
  "refs": [
    {"id": "najafi-part1", "label": "Lesson Ch. 4"},
    {"type": "video", "id": "3b1b-essence-calc", "label": "Calculus intuition"}
  ]
}
```

Optional canvas plot: `<canvas class="plot" data-plot="hoeffding-vs-chebyshev"></canvas>`
(registered types in `deck.js`: `hoeffding-vs-chebyshev`, `mom-blocks`, `ecdf`).

## Sources policy

- Open notes / arXiv / OCW / author-posted UML PDF → stored in `sources/open/`.
- Commercial textbooks (Mohri, Wainwright) → catalog links only, not redistributed.
