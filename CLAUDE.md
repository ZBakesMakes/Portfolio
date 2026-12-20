# Portfolio site: notes for Claude

Static site for GitHub Pages. No framework, no npm build.

- Page text and project content live in `_src/pages.py`. Shared header, footer and the project-page layout live in `_src/build.py`.
- After editing either file, run `python3 _src/build.py` from the repo root. It regenerates every `.html` file in the root. Commit the source and the generated HTML together.
- Never hand-edit a generated `.html` file without making the same change in `_src/pages.py`, or the next build will undo it.
- Styles: `css/style.css` (color tokens at the top; dark mode follows the OS). The build adds a `?v=` content hash to the stylesheet and `js/skills-map.js` links so browsers never serve a stale copy; rebuild after editing either.
- Images: `img/`, web-sized JPGs (long side 1000–1800 px, quality ~82). Never commit full-size phone photos or HEIC files.
- `_src/` is ignored by GitHub Pages (Jekyll skips underscore folders), so do not add a `.nojekyll` file.
- Links between pages are relative (`pcb.html`, `img/x.jpg`) so the site works both at `username.github.io/portfolio` and on a custom domain.
- Only claim what the owner has confirmed. Keep power figures marked as estimates until measured.
- The site is served at https://zbakerengineering.com. The `CNAME` file in the root holds that domain: never delete or overwrite it.
- `resume.pdf` is generated outside this repo; replace it with the latest general resume when it changes.
