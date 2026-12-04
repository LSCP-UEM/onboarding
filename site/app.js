// Scroll progress, section tracking, copy buttons and a persistent checklist.
(() => {
  const root = document.documentElement;
  root.classList.add("js");
  const rail = document.querySelector(".rail ol");
  const links = [...document.querySelectorAll(".rail a")];
  const sections = links.map(a => document.getElementById(a.dataset.target)).filter(Boolean);

  let ticking = false;
  function update() {
    ticking = false;
    const max = root.scrollHeight - innerHeight;
    root.style.setProperty("--p", max > 0 ? Math.min(scrollY / max, 1) : 0);
    // Active section: last heading above 35% of the viewport
    const line = innerHeight * 0.35;
    let idx = -1;
    sections.forEach((s, i) => { if (s.getBoundingClientRect().top < line) idx = i; });
    links.forEach((a, i) => {
      a.classList.toggle("active", i === idx);
      a.classList.toggle("passed", i < idx);
      if (i === idx) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current");
    });
    // Rail fill reaches the active node
    if (rail && links.length > 1) {
      const frac = idx < 0 ? 0 : idx / (links.length - 1);
      rail.style.setProperty("--rp", frac);
    }
  }
  addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
  addEventListener("resize", update);
  update();

  // Reveal steps once as they enter the viewport
  const steps = document.querySelectorAll(".step");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
    }), { rootMargin: "0px 0px -15% 0px" });
    steps.forEach(s => io.observe(s));
  } else steps.forEach(s => s.classList.add("in"));

  // Videos: clicking a title opens an inline player under it (Ctrl/middle click still opens YouTube)
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  function closePlayer(li) {
    const p = li.querySelector(".player");
    if (!p) return;
    li.querySelector("a[aria-expanded]").setAttribute("aria-expanded", "false");
    p.classList.remove("open");
    const done = () => p.remove();
    reduce ? done() : p.addEventListener("transitionend", done, { once: true });
  }
  document.querySelectorAll('ol.videos > li a[href*="youtube.com/watch"]').forEach(a => {
    const id = new URL(a.href).searchParams.get("v");
    const li = a.closest("li");
    a.setAttribute("aria-expanded", "false");
    a.title = "Assistir aqui (Ctrl+clique abre no YouTube)";
    a.addEventListener("click", e => {
      if (e.ctrlKey || e.metaKey || e.shiftKey || e.button !== 0) return;
      e.preventDefault();
      if (li.querySelector(".player")) { closePlayer(li); return; }
      document.querySelectorAll("ol.videos > li").forEach(o => o !== li && closePlayer(o));
      const p = document.createElement("div");
      p.className = "player";
      p.innerHTML = `<div class="player-inner"><div class="frame"><iframe src="https://www.youtube-nocookie.com/embed/${id}?autoplay=1&rel=0" title="${a.textContent.replace(/"/g, "&quot;")}" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe></div><p class="player-links"><a href="${a.href}" target="_blank" rel="noopener">Abrir no YouTube</a><button type="button" class="player-close">Fechar vídeo</button></p></div>`;
      li.appendChild(p);
      p.querySelector(".player-close").addEventListener("click", () => { closePlayer(li); a.focus(); });
      a.setAttribute("aria-expanded", "true");
      void p.offsetHeight;  // commit the closed state so the opening transitions
      p.classList.add("open");
      setTimeout(() => p.scrollIntoView({ block: "nearest", behavior: reduce ? "auto" : "smooth" }), reduce ? 0 : 420);
    });
  });

  // Copy prompts
  const toast = document.querySelector(".toast");
  let tTimer;
  function notify(msg) {
    toast.textContent = msg; toast.classList.add("show");
    clearTimeout(tTimer); tTimer = setTimeout(() => toast.classList.remove("show"), 1800);
  }
  document.querySelectorAll(".prompt .copy").forEach(btn => {
    btn.addEventListener("click", async () => {
      const text = [...btn.parentElement.querySelectorAll("p")].map(p => p.innerText).join("\n")
        .trim().replace(/^["“]|["”]$/g, "");
      const fallback = () => {
        const ta = Object.assign(document.createElement("textarea"), { value: text });
        ta.style.cssText = "position:fixed;opacity:0"; document.body.appendChild(ta); ta.select();
        const ok = document.execCommand("copy"); ta.remove();
        if (!ok) throw new Error("copy failed");
      };
      try {
        try { await navigator.clipboard.writeText(text); } catch { fallback(); }
        btn.textContent = "Copiado"; btn.classList.add("done");
        notify("Prompt copiado. Cole no chat do agente.");
        setTimeout(() => { btn.textContent = "Copiar"; btn.classList.remove("done"); }, 1800);
      } catch {
        notify("Não foi possível copiar. Selecione o texto e use Ctrl+C.");
      }
    });
  });

  // Checklist remembered in this browser
  const KEY = "lscp-onboarding-checklist";
  let state = {};
  try { state = JSON.parse(localStorage.getItem(KEY)) || {}; } catch { state = {}; }
  document.querySelectorAll(".checklist input").forEach(box => {
    box.checked = !!state[box.dataset.k];
    box.addEventListener("change", () => {
      state[box.dataset.k] = box.checked;
      try { localStorage.setItem(KEY, JSON.stringify(state)); } catch {}
    });
  });
})();
