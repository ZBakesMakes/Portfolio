/* Skills page: field -> skill -> project tiles, plus the full technical skills list.
   Data comes from the #sm-data JSON block and the list's data-k / data-p attributes, both written by _src/pages.py.
   Pick a field to narrow skills and projects, a skill to narrow projects, or a project to see what it used.
   Every pick also filters the technical skills list. */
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
    const t = document.createElement("div");
    t.className = "sm-node sm-lp"; t.dataset.id = p.id; t.dataset.t = "p";
    t.innerHTML = `<button type="button" class="pick" aria-pressed="false">${p.img ? `<img src="${p.img}" alt="" loading="lazy">` : `<span class="g">${esc(p.glyph)}</span>`}<span><strong>${esc(p.name)}</strong><small>${esc(p.sub)}</small></span></button><a class="open" href="${p.href}" aria-label="Open ${esc(p.name)}">Open →</a>`;
    $("#sm-cp").append(t); byId[p.id] = {d: p, el: t};
  });
  const items = [...document.querySelectorAll("#all-skills li")];
  const cats = [...document.querySelectorAll("#all-skills .sm-cat")];

  // ---- state ----
  let pin = {f: null, s: null, p: null};
  function paint() {
    const f = pin.f && byId[pin.f].d, s = pin.s && skill(pin.s), p = pin.p && byId[pin.p].d;
    const on = new Set();
    if (p) {
      on.add(p.id); p.skills.forEach(x => { on.add(x); skill(x).f.forEach(y => on.add(y)); });
      PROJECTS.forEach(q => on.add(q.id));            // a picked project dims the others but keeps them visible
    } else {
      if (f) { on.add(f.id); f.skills.forEach(x => on.add(x)); }
      if (s) { on.add(s.id); s.f.forEach(x => on.add(x)); s.p.forEach(x => on.add(x)); }
      else if (f) f.projects.forEach(x => on.add(x));
    }
    const active = !!(f || s || p);
    const map = $("#sm-map");
    map.classList.toggle("sm-active", active);
    map.classList.toggle("sm-fpin", !!f);           // only a picked field narrows the skill list
    map.classList.toggle("sm-ppin", !!p);
    document.body.classList.toggle("sm-pinned", active);
    Object.values(byId).forEach(({d, el}) => {
      const picked = d.id === pin.f || d.id === pin.s || d.id === pin.p;
      el.classList.toggle("on", active && on.has(d.id));
      el.classList.toggle("sel", picked);
      const btn = el.tagName === "BUTTON" ? el : el.querySelector("button.pick");
      if (btn) btn.setAttribute("aria-pressed", String(picked));
    });

    // technical skills list
    const keys = s ? [s.id] : f ? f.skills : null;
    let shown = 0;
    items.forEach(li => {
      const ok = p ? li.dataset.p.split(" ").includes(p.id)
               : keys ? li.dataset.k.split(" ").some(k => keys.includes(k))
               : true;
      li.hidden = !ok; if (ok) shown++;
    });
    cats.forEach(c => { c.hidden = !c.querySelector("li:not([hidden])"); });
    const label = p ? p.name : s ? s.name : f ? f.name : "";
    $("#sm-inv-count").textContent = active ? `${shown} of ${items.length}` : String(items.length);
    const note = $("#sm-inv-note");
    note.hidden = !active;
    if (active) note.innerHTML = `Showing the technical skills behind <strong>${esc(label)}</strong>. <button type="button" class="sm-showall">Show all ${items.length}</button>`;

    const n = s ? s.p.length : f ? f.projects.length : PROJECTS.length;
    const jump = active ? ` <a href="#all-skills">${shown} technical skills ↓</a>` : "";
    $("#sm-readout").innerHTML = esc(
      p ? `${p.name}: ${p.skills.length} core skills` :
      s ? `${s.name}: ${n} project${n > 1 ? "s" : ""}` :
      f ? `${f.name}: ${f.skills.length} skills · ${n} projects` :
      `${FIELDS.length} fields · ${SKILLS.length} skills · ${PROJECTS.length} projects`) + jump;
  }

  // ---- events ----
  function clear() { pin = {f: null, s: null, p: null}; paint(); }
  $("#sm-map").addEventListener("click", e => {
    if (e.target.closest("a.open")) return;           // "Open →" goes to the project page
    const n = e.target.closest("[data-t]");
    if (!n) return;
    const id = n.dataset.id, t = n.dataset.t;
    if (t === "p") pin = pin.p === id ? {f: null, s: null, p: null} : {f: null, s: null, p: id};
    else if (t === "f") pin = (pin.f === id && !pin.s) ? {f: null, s: null, p: null} : {f: id, s: null, p: null};
    else if (pin.s === id) pin.s = null;
    else { pin.s = id; pin.p = null; if (pin.f && !skill(id).f.includes(pin.f)) pin.f = null; }
    paint();
  });
  $("#sm-reset").addEventListener("click", clear);
  document.getElementById("all-skills").addEventListener("click", e => { if (e.target.closest(".sm-showall")) clear(); });
  document.addEventListener("keydown", e => { if (e.key === "Escape") clear(); });
  paint();
})();
