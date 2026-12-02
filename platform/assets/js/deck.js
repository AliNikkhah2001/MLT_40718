/* MLT interactive deck engine */
(function () {
  "use strict";

  const state = {
    modules: [],
    slides: [], // flat {moduleId, moduleTitle, slide}
    index: 0,
    catalog: null,
  };

  const $ = (sel, el = document) => el.querySelector(sel);
  const $$ = (sel, el = document) => [...el.querySelectorAll(sel)];

  function renderMath(root) {
    if (window.renderMathInElement) {
      renderMathInElement(root, {
        delimiters: [
          { left: "$$", right: "$$", display: true },
          { left: "$", right: "$", display: false },
        ],
        throwOnError: false,
      });
    }
  }

  function sourceHref(id) {
    if (!state.catalog) return null;
    const s = state.catalog.sources.find((x) => x.id === id);
    if (!s) return null;
    if (s.local) return `sources/${s.local}`;
    return s.url;
  }

  function videoHref(id) {
    if (!state.catalog) return null;
    const v = state.catalog.videos.find((x) => x.id === id);
    return v ? v.url : null;
  }

  function refChips(refs) {
    if (!refs || !refs.length) return "";
    const bits = refs
      .map((r) => {
        if (r.type === "video") {
          const href = videoHref(r.id) || r.url;
          return href
            ? `<a class="chip" href="${href}" target="_blank" rel="noopener">Video · ${r.label || r.id}</a>`
            : "";
        }
        const href = sourceHref(r.id) || r.url;
        const label = r.label || r.id;
        return href
          ? `<a class="chip" href="${href}" target="_blank" rel="noopener">${label}</a>`
          : `<span class="chip">${label}</span>`;
      })
      .filter(Boolean);
    return bits.length
      ? `<div class="refs"><span class="label">Further reading</span><div class="chip-row">${bits.join("")}</div></div>`
      : "";
  }

  function buildSlideHTML(s, moduleTitle) {
    return `
      <div class="eyebrow">${moduleTitle}</div>
      <h2>${s.title}</h2>
      ${s.kicker ? `<p class="kicker">${s.kicker}</p>` : ""}
      <div class="body">${s.html}</div>
      ${refChips(s.refs)}
    `;
  }

  function attachSlideQuiz(art, slide) {
    if (!slide.quiz || !slide.quiz.length) return;
    const body = art.querySelector(".body");
    if (!body || body.querySelector("[data-quiz]")) return;
    const host = document.createElement("div");
    host.setAttribute("data-quiz", JSON.stringify(slide.quiz));
    body.appendChild(host);
  }

  function enhancePlayground(root) {
    if (!window.CoursePlayground) return;
    window.CoursePlayground.enhance(root);
    window.CoursePlayground.enhanceQuizzes(root);
  }

  function mountSlides() {
    const stage = $(".stage");
    stage.innerHTML = "";
    state.slides.forEach((item, i) => {
      const art = document.createElement("article");
      art.className = "slide" + (i === state.index ? " active" : "");
      art.id = `slide-${i}`;
      art.dataset.module = item.moduleId;
      art.innerHTML = buildSlideHTML(item.slide, item.moduleTitle);
      attachSlideQuiz(art, item.slide);
      stage.appendChild(art);
    });
    renderMath(stage);
    enhancePlayground(stage);
    drawPlots();
  }

  function buildTOC() {
    const toc = $("#toc");
    toc.innerHTML = "";
    let offset = 0;
    state.modules.forEach((mod) => {
      const wrap = document.createElement("div");
      wrap.className = "toc-module";
      const head = document.createElement("button");
      head.type = "button";
      head.textContent = mod.title;
      head.addEventListener("click", () => goTo(offset));
      wrap.appendChild(head);
      const ol = document.createElement("ol");
      mod.slides.forEach((s, j) => {
        const li = document.createElement("li");
        const b = document.createElement("button");
        b.type = "button";
        b.textContent = s.title;
        const idx = offset + j;
        b.dataset.index = String(idx);
        b.addEventListener("click", () => goTo(idx));
        li.appendChild(b);
        ol.appendChild(li);
      });
      wrap.appendChild(ol);
      toc.appendChild(wrap);
      offset += mod.slides.length;
    });
  }

  function updateUI() {
    $$(".slide").forEach((el, i) => {
      el.classList.toggle("active", i === state.index);
    });
    $$("#toc button[data-index]").forEach((b) => {
      b.classList.toggle("active", Number(b.dataset.index) === state.index);
    });
    const item = state.slides[state.index];
    const prog = $("#progress");
    if (item) {
      prog.innerHTML = `<strong>${state.index + 1}</strong> / ${state.slides.length}
        · <span>${item.moduleTitle}</span>`;
    }
    $("#btn-prev").disabled = state.index <= 0;
    $("#btn-next").disabled = state.index >= state.slides.length - 1;
    location.hash = `s${state.index}`;
  }

  function goTo(i) {
    if (i < 0 || i >= state.slides.length) return;
    state.index = i;
    updateUI();
    $(".stage").scrollTop = 0;
    // Redraw plots on the newly visible slide (hidden canvases have width 0).
    // Re-enhance playgrounds/quizzes that may appear only on the active slide.
    const active = $(`#slide-${i}`);
    if (active) enhancePlayground(active);
    requestAnimationFrame(drawPlots);
  }

  function next() {
    goTo(state.index + 1);
  }
  function prev() {
    goTo(state.index - 1);
  }

  function drawPlots() {
    // Simple canvas plots where .plot[data-plot] exists
    $$("canvas.plot[data-plot]").forEach((cv) => {
      const type = cv.dataset.plot;
      const ctx = cv.getContext("2d");
      const w = (cv.width = cv.clientWidth || 640);
      const h = (cv.height = cv.clientHeight || 260);
      ctx.clearRect(0, 0, w, h);
      ctx.strokeStyle = "#ccc";
      ctx.beginPath();
      ctx.moveTo(40, h - 30);
      ctx.lineTo(w - 20, h - 30);
      ctx.moveTo(40, h - 30);
      ctx.lineTo(40, 20);
      ctx.stroke();
      ctx.fillStyle = "#555";
      ctx.font = "12px sans-serif";

      if (type === "hoeffding-vs-chebyshev") {
        // tail bounds vs n for epsilon=0.1
        const eps = 0.1;
        const N = 200;
        ctx.strokeStyle = "#6b1d1d";
        ctx.beginPath();
        for (let n = 5; n <= N; n++) {
          const p = Math.min(1, 1 / (4 * n * eps * eps)); // chebyshev rough
          const x = 40 + ((n - 5) / (N - 5)) * (w - 70);
          const y = h - 30 - p * (h - 60);
          n === 5 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
        }
        ctx.stroke();
        ctx.strokeStyle = "#1a3a5c";
        ctx.beginPath();
        for (let n = 5; n <= N; n++) {
          const p = Math.min(1, 2 * Math.exp(-2 * n * eps * eps));
          const x = 40 + ((n - 5) / (N - 5)) * (w - 70);
          const y = h - 30 - p * (h - 60);
          n === 5 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
        }
        ctx.stroke();
        ctx.fillStyle = "#6b1d1d";
        ctx.fillText("Chebyshev ~1/(4nε²)", w - 200, 36);
        ctx.fillStyle = "#1a3a5c";
        ctx.fillText("Hoeffding 2e^{-2nε²}", w - 200, 54);
        ctx.fillStyle = "#555";
        ctx.fillText("n →", w - 40, h - 10);
        ctx.fillText("P(dev≥ε)", 8, 18);
      }

      if (type === "mom-blocks") {
        const blocks = 7;
        const bw = (w - 80) / blocks;
        for (let i = 0; i < blocks; i++) {
          const bad = i === 2 || i === 5;
          ctx.fillStyle = bad ? "#f6ebe7" : "#e8eef4";
          ctx.strokeStyle = bad ? "#6b1d1d" : "#1a3a5c";
          const x = 50 + i * bw;
          const y = h / 2 - 30 + (bad ? -25 : (i % 3) * 8);
          ctx.fillRect(x, y, bw - 8, 50);
          ctx.strokeRect(x, y, bw - 8, 50);
          ctx.fillStyle = "#111";
          ctx.fillText("Y" + (i + 1), x + 8, y + 30);
        }
        ctx.fillStyle = "#555";
        ctx.fillText("median ignores minority of red (bad) blocks", 50, h - 12);
      }

      if (type === "ecdf") {
        ctx.strokeStyle = "#888";
        ctx.beginPath();
        ctx.moveTo(40, h - 30);
        for (let x = 0; x <= 1; x += 0.01) {
          const px = 40 + x * (w - 70);
          const py = h - 30 - (0.1 + 0.8 * x) * (h - 60);
          ctx.lineTo(px, py);
        }
        ctx.stroke();
        ctx.strokeStyle = "#1a3a5c";
        ctx.beginPath();
        const jumps = [0.12, 0.28, 0.31, 0.55, 0.7, 0.88];
        let yv = 0;
        ctx.moveTo(40, h - 30);
        jumps.forEach((j, idx) => {
          const px = 40 + j * (w - 70);
          const py0 = h - 30 - yv * (h - 60);
          ctx.lineTo(px, py0);
          yv = (idx + 1) / jumps.length;
          const py1 = h - 30 - yv * (h - 60);
          ctx.lineTo(px, py1);
        });
        ctx.lineTo(w - 20, h - 30 - yv * (h - 60));
        ctx.stroke();
        ctx.fillStyle = "#888";
        ctx.fillText("F", w - 80, 50);
        ctx.fillStyle = "#1a3a5c";
        ctx.fillText("F̂ₙ", w - 80, 70);
      }
    });
  }

  async function load() {
    const man = await fetch("content/manifest.json").then((r) => r.json());
    state.catalog = await fetch("sources/catalog.json").then((r) => r.json());
    const modules = [];
    for (const m of man.modules) {
      const data = await fetch(`content/modules/${m.file}`).then((r) => r.json());
      modules.push(data);
    }
    state.modules = modules;
    state.slides = [];
    modules.forEach((mod) => {
      mod.slides.forEach((slide) => {
        state.slides.push({
          moduleId: mod.id,
          moduleTitle: mod.title,
          slide,
        });
      });
    });

    $("#course-title").textContent = man.title;
    buildTOC();
    mountSlides();

    const hash = location.hash.match(/^#s(\d+)/);
    const start = hash ? Math.min(Number(hash[1]), state.slides.length - 1) : 0;
    goTo(start || 0);
  }

  function bind() {
    $("#btn-prev").addEventListener("click", prev);
    $("#btn-next").addEventListener("click", next);
    $("#btn-toc").addEventListener("click", () => {
      document.querySelector(".app").classList.toggle("sidebar-collapsed");
    });
    $("#btn-fs").addEventListener("click", () => {
      if (!document.fullscreenElement) document.documentElement.requestFullscreen();
      else document.exitFullscreen();
    });
    window.addEventListener("keydown", (e) => {
      if (e.target.matches("input,textarea")) return;
      if (e.key === "ArrowRight" || e.key === " " || e.key === "PageDown") {
        e.preventDefault();
        next();
      }
      if (e.key === "ArrowLeft" || e.key === "PageUp") {
        e.preventDefault();
        prev();
      }
      if (e.key === "Home") goTo(0);
      if (e.key === "End") goTo(state.slides.length - 1);
      if (e.key === "t") document.querySelector(".app").classList.toggle("sidebar-collapsed");
      if (e.key === "f") $("#btn-fs").click();
    });
  }

  bind();
  load().catch((err) => {
    console.error(err);
    $(".stage").innerHTML = `<article class="slide active"><h2>Failed to load deck</h2>
      <p>Serve this folder over HTTP (not <code>file://</code>):</p>
      <pre class="box">cd platform && python3 -m http.server 8765</pre>
      <p>${String(err)}</p></article>`;
  });
})();
