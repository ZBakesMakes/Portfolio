"""Generates the static portfolio pages into /home/claude/site.
Shared header/footer live here; page bodies live in pages.py."""
import hashlib, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from pages import PAGES, PROJECT_ORDER, PROJECTS

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def ver(rel):
    """Short content hash, appended as ?v= so browsers fetch a changed file instead of a cached copy."""
    with open(os.path.join(OUT, rel), "rb") as f:
        return hashlib.sha1(f.read()).hexdigest()[:8]
EMAIL = "zachbaker003@gmail.com"
SITE = "https://zbakerengineering.com"
LINKEDIN = "https://www.linkedin.com/in/bakerzachj/"
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@500;600&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">')

def header(active):
    def a(href, label, key, extra=""):
        cur = ' aria-current="page"' if key == active else ""
        return f'<a href="{href}"{cur}{extra}>{label}</a>'
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap">
  <a class="brand" href="index.html"><span class="brand-mark" aria-hidden="true">ZB</span><span class="brand-name">Zach Baker</span></a>
  <nav class="nav" aria-label="Main">
    {a("index.html#work","Work","work")}
    {a("skills.html","Skills","skills")}
    {a("about.html","About","about")}
    {a("resume.pdf","Resume","resume", ' target="_blank" rel="noopener"')}
    <a class="hide-sm" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>
  </nav>
</div></header>'''

FOOTER = f'''<footer class="site-footer"><div class="wrap">
  <p>© 2026 Zach Baker · Mechanical &amp; Bioengineering, University of Pittsburgh</p>
  <nav aria-label="Footer">
    <a href="mailto:{EMAIL}">{EMAIL}</a>
    <a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>
    <a href="resume.pdf" target="_blank" rel="noopener">Resume (PDF)</a>
  </nav>
</div></footer>'''

def doc(title, desc, active, body, og_img="img/gait-kit.jpg", path=""):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="Personal engineering portfolio of a mechanical and bioengineering student: project case studies on a wearable gait tracker, a custom circuit board, an embedded handheld, and design course work, plus an about page. Clean light layout with photo cards.">
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}/{og_img}">
<meta property="og:url" content="{SITE}/{path}">
<link rel="canonical" href="{SITE}/{path}">
<meta name="theme-color" content="#f7f6f2">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
{FONTS}
<link rel="stylesheet" href="css/style.css?v={ver("css/style.css")}">
</head>
<body>
{header(active)}
<main id="main">
{body.replace('src="js/skills-map.js"', f'src="js/skills-map.js?v={ver("js/skills-map.js")}"')}
</main>
{FOOTER}
</body>
</html>
'''

def project_page(slug):
    p = PROJECTS[slug]
    i = PROJECT_ORDER.index(slug)
    prev = PROJECTS[PROJECT_ORDER[i - 1]] if i > 0 else None
    nxt = PROJECTS[PROJECT_ORDER[i + 1]] if i + 1 < len(PROJECT_ORDER) else None
    meta = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in p["meta"])
    toc = "".join(f'<li><a href="#{sid}">{label}</a></li>' for sid, label, _ in p["sections"])
    secs = "".join(f'<section id="{sid}"><h2>{label}</h2>{html}</section>' for sid, label, html in p["sections"])
    hero_cls = "p-hero contain" if p.get("hero_contain") else "p-hero"
    pager = '<nav class="pager" aria-label="More projects">'
    pager += (f'<a href="{prev["slug"]}.html"><small>← Previous</small>{prev["title"]}</a>' if prev else "<span></span>")
    pager += (f'<a class="next" href="{nxt["slug"]}.html"><small>Next →</small>{nxt["title"]}</a>' if nxt else "<span></span>")
    pager += "</nav>"
    body = f'''<div class="wrap">
  <a class="back" href="index.html#work">← All work</a>
  <header class="p-head">
    <p class="eyebrow">{p["eyebrow"]}</p>
    <h1>{p["title"]}</h1>
    <p class="lede">{p["lede"]}</p>
  </header>
  <dl class="meta">{meta}</dl>
  <figure class="{hero_cls}"><img src="img/{p["hero"]}" alt="{p["hero_alt"]}" width="1600" height="1000"></figure>
  <div class="p-body">
    <nav class="toc" aria-label="On this page"><p>On this page</p><ol>{toc}</ol></nav>
    <div class="content">{secs}</div>
  </div>
  {pager}
</div>'''
    return doc(f'{p["title"]} · Zach Baker', p["lede"], "work", body, f'img/{p["hero"]}', slug + '.html')

def main():
    os.makedirs(OUT, exist_ok=True)
    for name, (title, desc, active, body) in PAGES.items():
        with open(os.path.join(OUT, name), "w") as f:
            f.write(doc(title, desc, active, body, path="" if name == "index.html" else name))
    for slug in PROJECT_ORDER:
        with open(os.path.join(OUT, slug + ".html"), "w") as f:
            f.write(project_page(slug))
    print("built", list(PAGES) + [s + ".html" for s in PROJECT_ORDER])

if __name__ == "__main__":
    main()
