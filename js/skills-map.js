/* Skills page: field -> skill -> project tiles.
   Data comes from the #sm-data JSON block, which _src/pages.py writes.
   Pick a field to narrow the skills and projects; pick a skill to narrow the projects. */
(() => {
  const DATA = JSON.parse(document.getElementById("sm-data").textContent);
  const FIELDS = DATA.fields, SKILLS = DATA.skills, PROJECTS = DATA.projects;
  const $ = s => document.querySelector(s);
  const esc = s => s.replace(/&/g, "&amp;").replace(/</g, "&lt;");
  const skill = id => SKILLS.find(s => s.id === id);
  const byId = {};   // id -> {d, el}

  // ---- derived links ----
  FIELDS.forEach(f => {
    f.skills = SKILLS.filter(s => s.f.includes(f.id)).map(s => s.id);
    f.projects = [...new Set(f.skills.flatMap(id => skill(id).p))];
  });
  PROJECTS.forEach(p => { p.skills = SKILLS.filter(s => s.p.includes(p.id)).map(s => s.id); });

  // ---- tiles ----
  FIELDS.forEach(f => {
    const b = document.createElement("button");
    b.type = "button"; b.className = "sm-node sm-lf"; b.dataset.id = f.id; b.dataset.t = "f";
    b.innerHTML = `<strong>${esc(f.name)}</strong><span class="short">${esc(f.short)}</span><small>${f.skills.length} skills · ${f.projects.length} projects</small>`;
    $("#sm-cf").append(b); byId[f.id] = {d: f, el: b};
  });
  SKILLS.forEach(s => {
    const b = document.createElement("button");
    b.type = "button"; b.className = "sm-node sm-ls"; b.dataset.id = s.id; b.dataset.t = "s";
    b.title = s.note; b.textContent = s.name;
    $("#sm-cs").append(b); byId[s.id] = {d: s, el: b};
  });
  PROJECTS.forEach(p => {
    const a = document.createElement("a");
    a.className = "sm-node sm-lp"; a.href = p.href; a.dataset.id = p.id; a.dataset.t = "p";
    a.innerHTML = `${p.img ? `<img src="${p.img}" alt="" loading="lazy">` : `<span class="g">${esc(p.glyph)}</span>`}<span><strong>${esc(p.name)}</strong><small>${esc(p.sub)}</small></span>`;
    $("#sm-cp").append(a); byId[p.id] = {d: p, el: a};
  });

  // ---- state ----
  let pin = {f: null, s: null};
  function paint() {
    const f = pin.f && byId[pin.f].d, s = pin.s && skill(pin.s);
    const on = new Set();
    if (f) { on.add(f.id); f.skills.forEach(x => on.add(x)); }
    if (s) { on.add(s.id); s.f.forEach(x => on.add(x)); s.p.forEach(x => on.add(x)); }
    else if (f) f.projects.forEach(x => on.add(x));
    const active = !!(f || s);
    $("#sm-map").classList.toggle("sm-active", active);
    $("#sm-map").classList.toggle("sm-fpin", !!f);   // only a picked field narrows the skill list
    document.body.classList.toggle("sm-pinned", active);
    Object.values(byId).forEach(({d, el}) => {
      el.classList.toggle("on", active && on.has(d.id));
      el.classList.toggle("sel", d.id === pin.f || d.id === pin.s);
      if (el.tagName === "BUTTON") el.setAttribute("aria-pressed", String(d.id === pin.f || d.id === pin.s));
    });
    const n = s ? s.p.length : f ? f.projects.length : PROJECTS.length;
    $("#sm-readout").textContent =
      s ? `${s.name}: ${n} project${n > 1 ? "s" : ""}` :
      f ? `${f.name}: ${f.skills.length} skills · ${n} projects` :
      `${FIELDS.length} fields · ${SKILLS.length} skills · ${PROJECTS.length} projects`;
  }

  // ---- events ----
  function clear() { pin = {f: null, s: null}; paint(); }
  $("#sm-map").addEventListener("click", e => {
    const n = e.target.closest("[data-t]");
    if (!n || n.dataset.t === "p") return;
    const id = n.dataset.id;
    if (n.dataset.t === "f") pin = (pin.f === id && !pin.s) ? {f: null, s: null} : {f: id, s: null};
    else if (pin.s === id) pin.s = null;
    else { pin.s = id; if (pin.f && !skill(id).f.includes(pin.f)) pin.f = null; }
    paint();
  });
  $("#sm-reset").addEventListener("click", clear);
  document.addEventListener("keydown", e => { if (e.key === "Escape") clear(); });
  paint();
})();
