# pasin-buakhaw.github.io

Personal research site of Pasin Buakhaw. Built with [al-folio](https://github.com/alshedivat/al-folio) v1.2 (Jekyll),
deployed to GitHub Pages by `.github/workflows/deploy.yml` (it builds and pushes `_site/` to the `gh-pages` branch).
The build spec is `SITE_SPEC.md`.

## TODO(Pasin): things only you can fill in

| What | Where |
|---|---|
| Profile photo (square, ~800 px) | put it in `assets/img/`, set `profile_image:` in `_pages/about.md`; set `og_image:` in `_config.yml` to its full URL (social preview) |
| Chula student email | `chula_email:` in `_pages/about.md` |
| ACL Anthology author page URL, Google Scholar id | `_data/socials.yml` (commented entries) |
| Exact months of news items marked `TODO(Pasin)` | `_news/*.md`: set `date:` and delete `date_label:` |
| "Currently" box | `_data/currently.yml` |
| Project images (KaiToM, SRS) + detail text | `_projects/*.md` (`img:` and the body) |
| KaiToM scene video (optional) | `assets/video/KaiToM_krengjai_scenes.mp4`, then uncomment the `<video>` in `_projects/1_kaitom.md` |
| Check the UbiComp project page spelling "darthmouth" | `_bibliography/papers.bib` (the URL does resolve today) |
| CV PDF | `assets/pdf/Pasin_Buakhaw_CV.pdf` — the CV page shows the embed + download button as soon as the file exists |
| giscus category id | see "Like button" below |
| Real Hobby posts and photos | replace the four `_posts/*placeholder*` posts and `assets/img/blog/placeholder-*` |

## Editing the site in the browser (/admin)

Go to https://pasin-buakhaw.github.io/admin/ (Sveltia CMS). You can create, edit and delete Hobby posts, projects
and news, and edit the About page, "Currently" box, social links and the BibTeX. Every save is a commit to `main`;
the site redeploys in about 2 minutes.

Sign in with **"Sign In Using Access Token"**. Make a fine-grained token at
https://github.com/settings/personal-access-tokens/new → Repository access: only `pasin-buakhaw.github.io` →
Permissions: **Contents: Read and write**. The token stays in that browser only; nobody without write access to
this repo can save, even if they open /admin.

Photos uploaded there are converted to WebP (max 1600 px) with EXIF/GPS removed in the browser. Add them to a post
with the **Photo gallery** field. Settings in `_config.yml` (giscus id, colours, etc.) are edited on GitHub or locally.

## Local preview

Follow al-folio's current install docs. Short version: `bundle install && bundle exec jekyll serve` → http://localhost:4000
(or `docker compose up` → http://localhost:8080).

## Writing a Hobby post

1. Prepare photos (resizes to 1600 px + 600 px thumbnail, converts to WebP, **strips all EXIF incl. GPS**):

   ```bash
   pip install pillow
   python3 scripts/prepare_images.py 2026-12-hike ~/Pictures/hike/   # folder or files
   exiftool -gps:all assets/img/blog/2026-12-hike/*.webp             # optional check: should print nothing
   ```

   Always run this before committing photos. Phone photos carry your location.
2. Copy `_posts/_template.md` to `_posts/YYYY-MM-DD-slug.md` and fill in the front matter.
   `categories:` is one of `hiking-travel`, `photography`, `games-anime-books`, `conferences`.
3. Galleries: `{% include gallery.liquid images="2026-12-hike/01.webp, 2026-12-hike/02.webp" caption="Day 1" %}`
   (paths relative to `assets/img/blog/`; click opens a lightbox).

## Like button (giscus)

Hobby posts end with a giscus box: a reactions bar (👍 ❤️ 🎉 …) plus comments, stored in this repo's GitHub Discussions.
It only appears on Hobby posts. **Friends without a GitHub account can read posts but cannot like or comment.**

Setup (one time):
1. Repo is public ✔. Discussions: Settings → General → Features → Discussions.
2. Install the giscus app on this repo: https://github.com/apps/giscus
3. In Discussions, create a category **Hobby likes** with type **Announcement**.
4. On https://giscus.app enter the repo, pick that category, copy `data-category-id` into `giscus.category_id` in `_config.yml`
   (`repo_id` is already filled). Until then the post shows a TODO note instead of the like box.

## Local changes to al-folio (for future upgrades)

- `_layouts/bib.liquid` — copy of al_folio_core 1.0.15's, with `+` added to the superscript author markers.
- `_layouts/post.liquid` — Hobby post layout (cover, sticker, location/dates, paper chip, giscus).
- `_layouts/home.liquid`, `_includes/*` — About page, news list, gallery, sticker badge, giscus.
- `assets/css/main.scss` — al_folio_core's file plus `@use "custom";` → `_sass/_custom.scss` (palette, fonts, Hobby styles).

Run `bundle exec al-folio upgrade overrides audit` after upgrading al-folio gems to see if these drifted.
