# Zach Baker portfolio

Personal engineering portfolio for Zach Baker. Plain HTML and CSS, no build step required.

## Structure
- `index.html` home and project list
- `about.html` bio, experience, tools
- `<project>.html` one page per project
- `css/style.css` all styles (colors are variables at the top)
- `img/` web-sized images
- `resume.pdf` linked from every page

## Publish on GitHub Pages
1. The repo must be public, or your account needs GitHub Pro (free for students through the GitHub Student Developer Pack).
2. In the repo: Settings → Pages → Source: "Deploy from a branch", branch `main`, folder `/ (root)`.
3. The site goes live at `https://<your-username>.github.io/portfolio` within a minute or two.

## Custom domain (after you buy it)
1. Buy the domain (e.g. Cloudflare Registrar or Namecheap).
2. At your registrar, add DNS records:
   - `A` records for `@` pointing to 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153
   - `CNAME` record for `www` pointing to `<your-username>.github.io`
3. In the repo: Settings → Pages → Custom domain → enter the domain → Save, then tick "Enforce HTTPS" once it's available.

## Updating
- Page text lives in `_src/pages.py`; run `python3 _src/build.py` to regenerate the HTML.
- Quick typo fixes can be made in the `.html` file on github.com, but make the same fix in `_src/pages.py` so the next build keeps it.
- Add a project: add an entry to `PROJECTS` and `PROJECT_ORDER` in `_src/pages.py`, add its images to `img/`, and rebuild.
- Replace `resume.pdf` with your latest resume (keep the same file name).
