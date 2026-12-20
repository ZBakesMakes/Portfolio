/* Shapes carry fallback fill/stroke attributes so a stale or missing stylesheet
   never paints them solid black; css/style.css overrides them. */
/* Skills map: fields (inner ring) -> skills (middle ring) -> projects (outer ring).
   Data comes from the #sm-data JSON block, which _src/pages.py writes. */
(() => {
  const DATA = JSON.parse(document.getElementById("sm-data").textContent);
  const FIELDS = DATA.fields, SKILLS = DATA.skills, PROJECTS = DATA.projects;

  const $ = s => document.querySelector(s);
  const NS = "http://www.w3.org/2000/svg";
  const el = (tag, attrs = {}, parent) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (parent) parent.append(e); return e; };
  const esc = s => s.replace(/&/g, "&amp;").replace(/</g, "&lt;");
  const byId = {};   // id -> {d, t, els:[]}
  const reg = (d, t, node) => { (byId[d.id] ||= {d, t, els: []}).els.push(node); node.dataset.id = d.id; node.dataset.t = t; };
  const skill = id => SKILLS.find(s => s.id === id);

  // ---- derived links ----
  FIELDS.forEach(f => {
    f.skills = SKILLS.filter(s => s.f.includes(f.id)).map(s => s.id);
    f.projects = [...new Set(f.skills.flatMap(id => skill(id).p))];
  });
  PROJECTS.forEach(p => { p.skills = SKILLS.filter(s => s.p.includes(p.id)).map(s => s.id); });

  // ---- geometry ----
  const TAU = Math.PI * 2, START = -Math.PI / 2;
  const R = {hub: 80, fIn: 104, fOut: 180, skill: 320, proj: 470, thumb: 36};
  const pol = (r, a) => [r * Math.cos(a), r * Math.sin(a)];
  const wrapA = a => ((a % TAU) + TAU) % TAU;
  const circMean = as => Math.atan2(as.reduce((s, a) => s + Math.sin(a), 0), as.reduce((s, a) => s + Math.cos(a), 0));

  SKILLS.forEach((s, i) => s.a = START + i * TAU / SKILLS.length);
  // field sectors: centered on the circular mean of their skills, borders halfway to the neighbors
  FIELDS.forEach(f => f.c = wrapA(circMean(f.skills.map(id => skill(id).a))));
  const fSorted = [...FIELDS].sort((a, b) => a.c - b.c), nF = fSorted.length;
  fSorted.forEach((f, i) => {
    const prev = fSorted[(i + nF - 1) % nF], next = fSorted[(i + 1) % nF];
    f.a0 = f.c - wrapA(f.c - prev.c) / 2;
    f.a1 = f.c + wrapA(next.c - f.c) / 2;
  });
  // projects: sort by the mean angle of their skills, then space evenly at the best rotation
  PROJECTS.forEach(p => p.m = wrapA(circMean(p.skills.map(id => skill(id).a))));
  const pSorted = [...PROJECTS].sort((a, b) => a.m - b.m);
  const step = TAU / PROJECTS.length;
  const off = circMean(pSorted.map((p, i) => p.m - i * step));
  pSorted.forEach((p, i) => p.a = off + i * step);

  // ---- draw rings ----
  const svg = $("#sm-radial");
  const gRings = el("g", {}, svg), gWires = el("g", {}, svg), gPads = el("g", {}, svg), gNodes = el("g", {}, svg);
  [R.skill, R.proj].forEach(r => el("circle", {class: "ring", r, fill: "none", stroke: "#dcd8ce"}, gRings));

  function arc(r, a0, a1, rev) {
    const [x0, y0] = pol(r, rev ? a1 : a0), [x1, y1] = pol(r, rev ? a0 : a1);
    return `M${x0},${y0} A${r},${r} 0 ${(a1 - a0) > Math.PI ? 1 : 0} ${rev ? 0 : 1} ${x1},${y1}`;
  }
  function sector(rIn, rOut, a0, a1) {
    const [ax, ay] = pol(rOut, a0), [bx, by] = pol(rOut, a1), [cx, cy] = pol(rIn, a1), [dx, dy] = pol(rIn, a0);
    const large = (a1 - a0) > Math.PI ? 1 : 0;
    return `M${ax},${ay} A${rOut},${rOut} 0 ${large} 1 ${bx},${by} L${cx},${cy} A${rIn},${rIn} 0 ${large} 0 ${dx},${dy} Z`;
  }
  // radial S-curve from (r0,a0) out to (r1,a1)
  function wire(r0, a0, r1, a1) {
    let d = a1 - a0; d = Math.atan2(Math.sin(d), Math.cos(d)); a1 = a0 + d;
    const rm = (r0 + r1) / 2;
    const p = [pol(r0, a0), pol(rm, a0), pol(rm, a1), pol(r1, a1)];
    return `M${p[0]} C${p[1]} ${p[2]} ${p[3]}`;
  }
  const pads = new Map(), wires = [];
  const pad = (key, id, r, a) => { if (!pads.has(key)) { const [x, y] = pol(r, a); pads.set(key, {id, e: el("circle", {class: "pad", cx: x, cy: y, r: 4, fill: "#f7f6f2", stroke: "#dcd8ce"}, gPads)}); } };

  // hub
  const hub = el("g", {}, gNodes);
  el("circle", {class: "hub", r: R.hub, fill: "#fff", stroke: "#dcd8ce"}, hub);
  const hubA = el("text", {class: "hub-a", "text-anchor": "middle", y: -1}, hub);
  const hubB = el("text", {class: "hub-b", "text-anchor": "middle", y: 22}, hub);
  hub.addEventListener("click", () => clear());

  // fields
  const GAP = 0.03, EDGE = 0.12;
  FIELDS.forEach(f => {
    const g = el("g", {class: "n fld", tabindex: "0", role: "button", "aria-label": f.name}, gNodes);
    el("path", {class: "sector shape", fill: "#fff", stroke: "#dcd8ce", d: sector(R.fIn, R.fOut, f.a0 + GAP, f.a1 - GAP)}, g);
    const mid = wrapA((f.a0 + f.a1) / 2), lower = mid > 0.2 && mid < Math.PI - 0.2;
    el("path", {id: "sm-arc-" + f.id, d: arc((R.fIn + R.fOut) / 2 + (lower ? 5 : -5), f.a0, f.a1, lower), fill: "none"}, g);
    const t = el("text", {class: "sector-label", "dominant-baseline": "middle"}, g);
    el("textPath", {href: "#sm-arc-" + f.id, startOffset: "50%", "text-anchor": "middle"}, t).textContent = f.k;
    el("title", {}, g).textContent = f.name;
    reg(f, "f", g);
  });

  // skills
  SKILLS.forEach(s => {
    const [x, y] = pol(R.skill, s.a);
    const g = el("g", {class: "n sk", tabindex: "0", role: "button", "aria-label": `${s.name}: ${s.note}`, transform: `translate(${x},${y})`}, gNodes);
    s.rect = el("rect", {class: "pill shape", fill: "#fff", stroke: "#dcd8ce", rx: 19, ry: 19, height: 38, y: -19}, g);
    s.text = el("text", {class: "pill-label", "text-anchor": "middle", "dominant-baseline": "central"}, g);
    s.text.textContent = s.short;
    el("title", {}, g).textContent = `${s.name}: ${s.note}`;
    reg(s, "s", g);
    // field -> skill wires leave the sector's outer edge, clamped inside the sector
    s.f.forEach(fid => {
      const f = FIELDS.find(x => x.id === fid), span = f.a1 - f.a0, rel = wrapA(s.a - f.a0);
      const a = rel <= span ? f.a0 + Math.min(Math.max(rel, EDGE), span - EDGE)
                            : ((rel - span) < (TAU - rel) ? f.a1 - EDGE : f.a0 + EDGE);
      wires.push({a: fid, b: s.id, e: el("path", {class: "wire", fill: "none", stroke: "#dcd8ce", d: wire(R.fOut, a, R.skill - 19, s.a)}, gWires)});
      pad(fid + "@" + a.toFixed(3), fid, R.fOut, a);
    });
  });

  // projects
  PROJECTS.forEach(p => {
    const [x, y] = pol(R.proj, p.a);
    const a = el("a", {href: p.href, class: "n pj", "aria-label": `${p.name}, ${p.sub}`}, gNodes);
    const g = el("g", {transform: `translate(${x},${y})`}, a);
    const cp = el("clipPath", {id: "sm-clip-" + p.id}, g); el("circle", {r: R.thumb}, cp);
    el("circle", {class: "thumb-ring shape", r: R.thumb + 1, fill: "#f4e6dd", stroke: "#dcd8ce"}, g);
    if (p.img) el("image", {href: p.img, x: -R.thumb, y: -R.thumb, width: R.thumb * 2, height: R.thumb * 2, "clip-path": `url(#sm-clip-${p.id})`, preserveAspectRatio: "xMidYMid slice"}, g);
    else el("text", {class: "glyph", "text-anchor": "middle", "dominant-baseline": "central"}, g).textContent = p.glyph;
    // label sits outside the ring
    const c = Math.cos(p.a), sn = Math.sin(p.a);
    const anchor = Math.abs(c) < 0.4 ? "middle" : c > 0 ? "start" : "end";
    let lx, ly;
    if (anchor === "middle") { lx = 0; ly = sn > 0 ? R.thumb + 26 : -R.thumb - 30; }
    else { lx = c * (R.thumb + 14); ly = sn * (R.thumb + 14) - 3; }
    el("text", {class: "pj-name", "text-anchor": anchor, x: lx, y: ly}, g).textContent = p.name;
    el("text", {class: "pj-sub", "text-anchor": anchor, x: lx, y: ly + 19}, g).textContent = p.sub;
    reg(p, "p", a);
    p.skills.forEach(sid => {
      wires.push({a: sid, b: p.id, e: el("path", {class: "wire", fill: "none", stroke: "#dcd8ce", d: wire(R.skill + 19, skill(sid).a, R.proj - R.thumb - 2, p.a)}, gWires)});
    });
    pad(p.id + "<", p.id, R.proj - R.thumb - 2, p.a);
  });

  // size pills to their text, then fit the viewBox (centered) to the drawing
  function layout() {
    if (!svg.getBoundingClientRect().width) return;   // hidden on narrow screens
    SKILLS.forEach(s => { const w = s.text.getComputedTextLength() + 30; s.rect.setAttribute("width", w); s.rect.setAttribute("x", -w / 2); });
    const b = gNodes.getBBox(), m = 12;
    const hx = Math.max(-b.x, b.x + b.width) + m, hy = Math.max(-b.y, b.y + b.height) + m;
    svg.setAttribute("viewBox", `${-hx} ${-hy} ${hx * 2} ${hy * 2}`);
  }

  // ---- list version (narrow screens) ----
  FIELDS.forEach(f => { const b = document.createElement("button"); b.type = "button"; b.className = "sm-node sm-lf"; b.textContent = f.short; $("#sm-cf").append(b); reg(f, "f", b); });
  SKILLS.forEach(s => { const b = document.createElement("button"); b.type = "button"; b.className = "sm-node sm-ls"; b.textContent = s.name; $("#sm-cs").append(b); reg(s, "s", b); });
  PROJECTS.forEach(p => {
    const a = document.createElement("a"); a.className = "sm-node sm-lp"; a.href = p.href;
    a.innerHTML = `${p.img ? `<img src="${p.img}" alt="" loading="lazy">` : `<span class="g">${esc(p.glyph)}</span>`}<span><strong>${esc(p.name)}</strong><small>${esc(p.sub)}</small></span>`;
    $("#sm-cp").append(a); reg(p, "p", a);
  });

  // ---- state ----
  let pin = {f: null, s: null}, hover = null;
  function activeSet() {
    const src = hover || (pin.s ? {t: "s", id: pin.s} : pin.f ? {t: "f", id: pin.f} : null);
    if (!src) return null;
    const on = new Set(), sel = new Set([src.id]); let lit;
    if (src.t === "f") {
      const f = byId[src.id].d; on.add(f.id); f.skills.forEach(x => on.add(x)); f.projects.forEach(x => on.add(x));
      lit = (a, b) => a === f.id || (f.skills.includes(a) && on.has(b));
    } else if (src.t === "s") {
      const s = byId[src.id].d; on.add(s.id); s.f.forEach(x => on.add(x)); s.p.forEach(x => on.add(x));
      lit = (a, b) => a === s.id || b === s.id;
      // keep the pinned field's other skills visible so you can switch between them
      if (!hover && pin.f) { sel.add(pin.f); byId[pin.f].d.skills.forEach(x => on.add(x)); }
    } else {
      const p = byId[src.id].d; on.add(p.id);
      p.skills.forEach(s => { on.add(s); skill(s).f.forEach(f => on.add(f)); });
      lit = (a, b) => b === p.id || p.skills.includes(b);
    }
    return {on, sel, lit, src};
  }
  function describe(st) {
    if (!st) return ["Zach Baker", "ME + BioE · Pitt"];
    const d = byId[st.src.id].d;
    if (st.src.t === "f") return [d.short, `${d.skills.length} skills · ${d.projects.length} projects`];
    if (st.src.t === "s") return [d.short, `${d.p.length} project${d.p.length > 1 ? "s" : ""}`];
    return [d.short, `${d.skills.length} skills`];
  }
  function paint() {
    const st = activeSet();
    $("#sm-map").classList.toggle("sm-active", !!st);
    document.body.classList.toggle("sm-pinned", !!(pin.f || pin.s));
    Object.values(byId).forEach(({d, els}) => els.forEach(e => {
      e.classList.toggle("on", !!st && st.on.has(d.id));
      e.classList.toggle("sel", !!st && st.sel.has(d.id));
      if (e.getAttribute("role") === "button" || e.tagName === "BUTTON") e.setAttribute("aria-pressed", String(d.id === pin.f || d.id === pin.s));
    }));
    const litIds = new Set();
    wires.forEach(w => { const on = !!st && st.lit(w.a, w.b); w.e.classList.toggle("on", on); if (on) { litIds.add(w.a); litIds.add(w.b); } });
    pads.forEach(p => p.e.classList.toggle("on", !!st && litIds.has(p.id)));
    const [a, b] = describe(st);
    hubA.textContent = a; hubB.textContent = b;
    $("#sm-readout").textContent = st ? `${byId[st.src.id].d.name}: ${b}` : `${FIELDS.length} fields · ${SKILLS.length} skills · ${PROJECTS.length} projects`;
  }

  // ---- events ----
  function clear() { pin = {f: null, s: null}; hover = null; paint(); }
  function select(t, id) {
    if (t === "f") pin = (pin.f === id && !pin.s) ? {f: null, s: null} : {f: id, s: null};
    else if (t === "s") {
      if (pin.s === id) pin.s = null;
      else { pin.s = id; if (pin.f && !skill(id).f.includes(pin.f)) pin.f = null; }
    }
    hover = null; paint();
  }
  const map = $("#sm-map");
  const target = e => e.target.closest?.("[data-t]");
  map.addEventListener("click", e => { const n = target(e); if (n && n.dataset.t !== "p") select(n.dataset.t, n.dataset.id); });
  svg.addEventListener("keydown", e => { const n = target(e); if (n && n.dataset.t !== "p" && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); select(n.dataset.t, n.dataset.id); } });
  if (matchMedia("(hover:hover) and (pointer:fine)").matches) {
    svg.addEventListener("pointerover", e => { const n = target(e); const h = n ? {t: n.dataset.t, id: n.dataset.id} : null; if (h?.id !== hover?.id) { hover = h; paint(); } });
    svg.addEventListener("pointerleave", () => { hover = null; paint(); });
  }
  map.addEventListener("focusin", e => { const n = target(e); if (n && n.dataset.t === "p") { hover = {t: "p", id: n.dataset.id}; paint(); } });
  map.addEventListener("focusout", () => { if (hover?.t === "p") { hover = null; paint(); } });
  $("#sm-reset").addEventListener("click", clear);
  document.addEventListener("keydown", e => { if (e.key === "Escape") clear(); });

  layout(); paint();
  if (document.fonts) document.fonts.ready.then(layout);
  addEventListener("resize", layout);
})();
