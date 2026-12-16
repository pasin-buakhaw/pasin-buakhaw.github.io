# Personal Research Website — Build Spec

Owner: **Pasin Buakhaw** (CEDT, Chulalongkorn University)
Builder: Claude Code
Stack: **al-folio** (Jekyll) on **GitHub Pages**
Language: **English** (whole site)

> Lines marked `TODO(Pasin)` need information from Pasin. Do not invent it. Leave the placeholder visible in the page so it is easy to find.

---

## 1. Goal and readers

The site has two jobs:

1. **Research (main job).** A professor or interviewer clicks the link in an email or CV and should know in 30 seconds what Pasin works on. They should then be able to reach his papers, his CV, and a contact address.
2. **Personality (second job).** A Hobby blog with photos shows who Pasin is outside research: hiking and travel, photography, games/anime/books, and conference trips.

Tone: **fun and personal, but still credible.** It should feel like a real student's site, not a company landing page and not a template with lorem ipsum. Research pages stay clean; the Hobby blog can be more playful.

---

## 2. Setup

- Start from the latest **al-folio** release. Follow its current README for install, local preview (Docker or `bundle exec jekyll serve`) and deploy. Do not copy setup steps from memory; the repo changes.
- Repo name: `TODO(Pasin): <github-username>.github.io` (user site, so the URL has no subpath).
- Deploy with the GitHub Actions workflow that ships with al-folio. GitHub Pages source = the branch that workflow publishes to.
- Remove every al-folio demo page, demo post, demo project, demo news item and demo bib entry. Nothing from the template demo should be left.
- Turn on dark mode (al-folio has it built in). Both themes must look good.

---

## 3. Navigation

Top nav, in this order:

| Tab | Page | Notes |
|---|---|---|
| **About** | `/` | Landing page |
| **Publications** | `/publications/` | From `papers.bib` |
| **Projects** | `/projects/` | Project cards |
| **Hobby** | `/blog/` | al-folio blog, renamed. Non-academic posts |
| **CV** | `/cv/` | Embedded PDF + download button |

The al-folio blog is used **only** for the Hobby tab. Research content does not go into blog posts.

---

## 4. Visual style ("personal and a bit fun")

Green palette chosen by Pasin: <https://colorhunt.co/palette/ebebd86375454552309ba685>
`#EBEBD8` · `#637545` · `#455230` · `#9BA685`

Use the colours by role. The contrast ratios below were computed; keep to these roles so text stays readable.

**Light mode**

| Role | Colour | Contrast note |
|---|---|---|
| Page background | `#F4F4EA` (lighter tint of `#EBEBD8`) | |
| Cards, "Currently" box, sections | `#EBEBD8` | |
| Body text | `#2B3320` (very dark olive) | 10.9 : 1 on `#EBEBD8` |
| Headings, links, Pasin's name in author lists | `#455230` | 7.0 : 1 on `#EBEBD8` (passes AA for all text) |
| Buttons, active nav, large accents | `#637545` | 4.2 : 1 on `#EBEBD8`: OK for large/bold text and button fills with light text; do **not** use for small body text |
| Muted text (dates, venues) | `#555B48` | 5.9 : 1 on `#EBEBD8` |
| Borders, dividers, badge fills, hover underline | `#9BA685` | 2.1 : 1: **decoration only, never text** |

**Dark mode**

| Role | Colour | Contrast note |
|---|---|---|
| Page background | `#1C2116` | |
| Cards | `#262C1E` | |
| Body text | `#EBEBD8` | 13.6 : 1 |
| Headings | `#C9D4B0` | 10.6 : 1 |
| Links, Pasin's name | `#9BA685` | 6.4 : 1 |
| Buttons / accents | `#637545` fill with `#EBEBD8` text | |

Hobby category badges may use soft tints made from the same greens (plus one neutral sand tone if four distinct badges are hard to tell apart). Badge text is always `#2B3320` or `#455230`.

Check contrast again after building: body text must pass WCAG AA in both modes.

Type:
- Body: **Source Sans 3** (same family as the CV).
- Headings: one font with more character, e.g. **Fraunces** or **Space Grotesk**. Pick one, use it only for headings.

Personality touches (small, not distracting):
- Hobby category badges look like small stickers: rounded, slightly rotated (±2°), each with its own soft colour and an emoji icon.
- Nav link hover: a hand-drawn style underline in `#9BA685`.
- Photo cards in the Hobby blog lift slightly on hover.
- A "Currently" box on the About page (see §5.1).
- No auto-playing audio, no heavy animation, no custom cursor.

---

## 5. Pages

### 5.1 About (`/`)

Layout, top to bottom:

1. **Profile block**
   - Photo: `TODO(Pasin): profile photo` (square crop, ~800 px, WebP/JPEG).
   - Name: Pasin Buakhaw
   - Line under name: `CEDT student · Chulalongkorn University · Bangkok, Thailand`
   - Icons: email, GitHub, LinkedIn (`https://www.linkedin.com/in/pasin-buakhaw/`), ACL Anthology author page `TODO(Pasin): check URL`, Google Scholar `TODO(Pasin): if exists`.
   - Email: show the Gmail and the Chula student address, obfuscated in the HTML (al-folio supports this). **No phone number anywhere on the site.**

2. **Short bio** — use this text as written (Pasin's own wording from his CV; do not rewrite):

   > CEDT student at Chulalongkorn University. Most of my projects start from a concept that is hard to measure, like student stress from phone sensor data, Kreng-Jai in Thai culture, or which Thai Supreme Court cases count as related, and I try to turn it into an experiment. Now I want to learn symbolic reasoning, so I can write these concepts as rules and check where a model's answer goes wrong.

3. **Research interests** as small tags:
   Symbolic reasoning · Knowledge representation & ontologies · Culturally grounded NLP · Rule-guided machine learning · Information retrieval

4. **"Currently" box** (small card, playful):
   - 🔬 Researching: `TODO(Pasin)` (one line, e.g. "symbolic reasoning for cultural norms")
   - 📖 Reading: `TODO(Pasin)`
   - 🎮 Playing: `TODO(Pasin)`
   - 🥾 Last trail: `TODO(Pasin)`
   Keep it in one data file (e.g. `_data/currently.yml`) so Pasin can update it without touching layout code.

5. **News** (al-folio `_news/`). Show the latest 5, with a link to all. Start with these. Dates marked TODO need the exact month from Pasin.

   | Date | Item |
   |---|---|
   | Nov 2026 | KaiToM published at **AACL-IJCNLP 2026** (main conference). |
   | `TODO(Pasin)` 2026 | Deka Retrieval accepted at the **NLLP Workshop @ EMNLP 2026** (first author). |
   | `TODO(Pasin)` 2026 | Color season classification paper at **FGVC13 @ CVPR 2026** (non-archival). |
   | Sep 2026 | Joined **GCI World**, Matsuo-Iwasawa Lab, The University of Tokyo. |
   | May 2026 | Started an NLP research internship at **VISAI.ai** (May–Jul 2026). |
   | `TODO(Pasin)` 2025 | Deflanderization selected for an **oral** at Wordplay @ EMNLP 2025; **2nd place** at CPDC 2025. |
   | `TODO(Pasin)` 2025 | Paper at **UbiComp/ISWC 2025**. |
   | `TODO(Pasin)` 2024 | First paper at **KSE 2024** (IEEE). |

6. **Selected publications**: the papers with `selected={true}` in the bib (see §5.2). Suggested: KaiToM, Deka Retrieval, KSE 2024.

### 5.2 Publications (`/publications/`)

- Source: `_bibliography/papers.bib`. Group by year, newest first.
- Pasin's name is highlighted (bold, `#455230`) in every author list. Use al-folio's own setting for this.
- Show `*` = equal contribution and `+` = corresponding author, with a one-line legend at the top of the page. Use al-folio's built-in way of marking these if it has one; otherwise add the symbols in the `author` field display and the legend by hand.
- Each entry shows a venue badge (al-folio `abbr`) and buttons where available: **PDF/HTML**, **Code**, **Project page**, **Video**.
- Award/oral note shown on the entry (al-folio `award` field if available).

Starter bib. **Fill only fields that are given here; do not invent pages, volumes or DOIs.** Fields that are unknown are left out.

```bibtex
@inproceedings{buakhaw2026deka,
  title     = {Deka Retrieval: Component-Level Criteria for Mining Legal Case Pairs in Thai Supreme Court Decisions},
  author    = {Buakhaw, Pasin and Akarajaradwong, Pawitsapak and Chaksangchaichot, Chompakorn},
  booktitle = {Proceedings of the Natural Legal Language Processing Workshop (NLLP) at EMNLP 2026},
  year      = {2026},
  html      = {https://aclanthology.org/2026.nllp-1.35/},
  abbr      = {NLLP@EMNLP},
  selected  = {true}
}

@inproceedings{kerdthaisong2026kaitom,
  title     = {KaiToM: A Benchmark for Culturally Informed Theory-of-Mind in Thai Context},
  author    = {Kerdthaisong, Kun and Buakhaw, Pasin and Sommuang, Wayupuk and Yongsatianchot, Nutchanon},
  booktitle = {Proceedings of AACL-IJCNLP 2026 (Volume 1: Long Papers)},
  year      = {2026},
  month     = nov,
  pages     = {2732--2755},
  html      = {https://aclanthology.org/2026.aacl-long.125/},
  code      = {https://github.com/Augustus2011/KAI-ToM},
  abbr      = {AACL-IJCNLP},
  selected  = {true}
}
% Equal contribution: Kerdthaisong, Buakhaw, Sommuang. Corresponding: Yongsatianchot.

@inproceedings{kolakul2026color,
  title     = {Perceptual Loss-Based Approaches to Personal Color Season Classification},
  author    = {Kolakul, Witsanupong and Buakhaw, Pasin and Sueeprasan, Suchita},
  booktitle = {FGVC13 Workshop at CVPR 2026 (non-archival)},
  year      = {2026},
  abbr      = {FGVC@CVPR}
}

@inproceedings{buakhaw2025deflanderization,
  title     = {Deflanderization for Game Dialogue: Balancing Character Authenticity with Task Execution in LLM-based NPCs},
  author    = {Buakhaw, Pasin and Kerdthaisong, Kun and Phenhiran, Phuree and Khlaisamniang, Pitikorn and Vorathammathorn, Supasate and Ittichaiwong, Piyalitt and Yongsatianchot, Nutchanon},
  booktitle = {Wordplay Workshop at EMNLP 2025},
  year      = {2025},
  html      = {https://arxiv.org/abs/2510.13586},
  abbr      = {Wordplay@EMNLP},
  award     = {Oral presentation · 2nd place, CPDC 2025}
}
% Equal contribution: first five authors. Corresponding: Ittichaiwong, Yongsatianchot.

@inproceedings{sommuang2025studentlife,
  title     = {LLM Agent-Based Simulation of Student Activities and Mental Health Using Smartphone Sensing Data},
  author    = {Sommuang, Wayupuk and Kerdthaisong, Kun and Buakhaw, Pasin and Wong, Aslan B. and Yongsatianchot, Nutchanon},
  booktitle = {UbiComp/ISWC 2025 Adjunct Proceedings},
  year      = {2025},
  html      = {https://arxiv.org/abs/2508.02679},
  website   = {https://darthmouthstudentsimulator.github.io/},
  abbr      = {UbiComp/ISWC}
}
% Equal contribution: first three authors. Corresponding: Wong, Yongsatianchot.
% TODO(Pasin): check that the project page URL spelling "darthmouth" is the real one.

@inproceedings{ngokpol2025beyond,
  title     = {Beyond One World: Benchmarking Superheroes in Role-Playing Across Multiversal Contexts},
  author    = {Ngokpol, Perapard and Kerdthaisong, Kun and Buakhaw, Pasin and Khlaisamniang, Pitikorn and Vorathammathorn, Supasate and Ittichaiwong, Piyalitt and Yongsatianchot, Nutchanon},
  booktitle = {Wordplay Workshop at EMNLP 2025},
  year      = {2025},
  html      = {https://arxiv.org/abs/2510.14351},
  abbr      = {Wordplay@EMNLP}
}
% Equal contribution: first five authors. Corresponding: Ittichaiwong, Yongsatianchot.

@inproceedings{buakhaw2024archaeology,
  title     = {Integrating Data Augmentation and Knowledge Graph Embedding for Enhanced Archaeological Information Extraction},
  author    = {Buakhaw, Pasin and Yongsatianchot, Nutchanon and Utasri, Tharathon and Takhom, Akkharawoot and Chansanam, Wirapong and Supnithi, Thepchai},
  booktitle = {2024 16th International Conference on Knowledge and System Engineering (KSE)},
  year      = {2024},
  publisher = {IEEE},
  doi       = {10.1109/KSE63888.2024.11063541},
  html      = {https://ieeexplore.ieee.org/document/11063541},
  abbr      = {KSE},
  selected  = {true}
}
% Corresponding: Takhom.
```

### 5.3 Projects (`/projects/`)

al-folio project cards in a grid (2 columns on desktop, 1 on mobile). Each card: image, title, one-line summary, tags, links.

| Project | Summary (one line) | Links | Image |
|---|---|---|---|
| **KaiToM** | A Theory-of-Mind benchmark on Kreng-Jai, with scene examples. | Paper, Code | `TODO(Pasin)`; optional: embed the 57-second scene video `KaiToM_krengjai_scenes.mp4` on the project detail page (muted, controls on, no autoplay). |
| **Aimwarin: Thai Career Guidance Chatbot with GraphRAG** (Jan 2025) | Re-implemented Microsoft's GraphRAG with career-specific entity and relation types, stored in Neo4j, and evaluated against vector RAG with RAGAS. | [Document](https://docs.google.com/document/d/1-hsnIwUMlmtHo2-FgRt3Fb9ZEyOyjYxl_DDIXmo3zCQ/edit?usp=sharing), [Demo](https://www.youtube.com/watch?v=QPHojB8Xc2Q) | Screenshot or YouTube thumbnail |
| **AI-Driven Assessment of Software Requirements Specifications** (Dec 2024) | Designed an LLM scoring ontology from the IEEE SRS template and had several LLMs score and justify Thai requirements. Advisors: Akkharawoot Takhom, Teeradaj Racharak. | none yet | `TODO(Pasin)` |

Each card links to a short detail page (`_projects/*.md`) with 1–3 paragraphs Pasin can write later. Start the detail pages with the one-line summary and a `TODO(Pasin): more detail` line.

### 5.4 CV (`/cv/`)

- Embed `assets/pdf/Pasin_Buakhaw_CV.pdf` and add a clear **Download CV** button at the top.
- Do not also build al-folio's YAML/JSON CV; one source (the PDF) is easier to keep up to date.

### 5.5 Hobby (`/blog/`)

This is the al-folio blog, renamed **Hobby** in the nav and page title.

**Categories** (each with a sticker badge, see §4):

| Category slug | Label | Emoji |
|---|---|---|
| `hiking-travel` | Hiking & Travel | 🥾 |
| `photography` | Photography | 📷 |
| `games-anime-books` | Games, Anime & Books | 🎮 |
| `conferences` | Conference Trips | 🎤 |

**Blog index page**
- Filter bar of the 4 category badges at the top + "All". Clicking one shows only that category (al-folio category pages are fine; a client-side filter is also fine).
- Posts shown as **cards with a cover photo**, title, date, category badge, and a 1–2 line excerpt. Grid: 3 columns desktop, 2 tablet, 1 mobile.

**Post layout**
- Large cover image at the top.
- Body is normal Markdown.
- **Photo gallery** support: a simple include so Pasin can write, for example:

  ```liquid
  {% include gallery.liquid images="2026-12-hike/01.jpg, 2026-12-hike/02.jpg, 2026-12-hike/03.jpg" caption="Day 1 on the trail" %}
  ```

  Grid of thumbnails; click opens a lightbox (al-folio already ships an image zoom/lightbox option; use it if possible instead of adding a new library).
- Optional `location` and `trip_dates` fields shown under the title for hiking/travel posts.
- `Conference Trips` posts may link to the related paper on the Publications page (front matter field `related_paper: kerdthaisong2026kaitom`, rendered as a small "Paper" chip).

**Post front matter template** (put this in `_posts/_template.md`, excluded from the build, so Pasin can copy it):

```yaml
---
layout: post
title: "TODO"
date: 2026-12-20
description: "One-line summary shown on the card"
categories: hiking-travel   # one of: hiking-travel, photography, games-anime-books, conferences
tags: []
cover: /assets/img/blog/2026-12-hike/cover.jpg
location: ""        # optional
trip_dates: ""      # optional
related_paper: ""   # optional, bib key, for conference posts
---
```

**Starter posts**: create one placeholder post per category so the layout can be checked, each clearly titled `TODO(Pasin): ...` with a sample gallery using neutral placeholder images. Pasin will replace them.

### 5.6 Like button on Hobby posts (GitHub sign-in)

Friends like a post by signing in with their GitHub account. Use **giscus**, which al-folio already supports for comments. giscus stores each post's likes and comments in a GitHub Discussion of the site repo, and shows a **reactions bar** (👍 ❤️ 🎉 …) above the comments. Visitors must sign in with GitHub to react; anyone can see the counts.

Setup (follow the current giscus and al-folio docs for exact steps):
1. Site repo must be **public**.
2. Turn on **Discussions** in the repo settings.
3. Install the **giscus GitHub App** on the repo.
4. Create a Discussion category for the blog, e.g. `Hobby likes`, using the **Announcements** type so only Pasin and giscus can create new threads.
5. Get the `repo-id` and `category-id` from giscus.app and put them in al-folio's giscus settings in `_config.yml`.

Settings:
- Mapping: `pathname` (one Discussion per post).
- **Reactions enabled.** This is the like button.
- Theme: a giscus theme that matches light/dark mode (al-folio switches it with the site theme).
- Input position: `top`, so the reactions bar and comment box sit right under the post.
- Lazy loading on.

Where it appears:
- **Only on Hobby blog posts.** Not on About, Publications, Projects or CV.
- At the end of each post, under a small heading like "Enjoyed this? Leave a 👍 with your GitHub account".
- Comments come with giscus. Keep them on (friends can leave a short note); Pasin can moderate in GitHub Discussions.

Not required now: showing like counts on the blog index cards. That needs calls to the GitHub API; skip it unless it can be done without putting any token in the site.

Note for the README: friends without a GitHub account can read posts but cannot like or comment.

---

## 6. Images

- Folder: `assets/img/blog/<post-slug>/`.
- Add a small script (e.g. `scripts/prepare_images.sh` or a Python script) that, for every new photo:
  1. resizes to max 1600 px on the long side, plus a 600 px thumbnail,
  2. converts to WebP (keep a JPEG fallback only if al-folio needs it),
  3. **strips all EXIF metadata, especially GPS location.** This matters: hiking and travel photos from a phone carry location data.
- Document in the README how to run it before committing photos.
- All images need `alt` text. The gallery include takes captions; fall back to the post title.

---

## 7. Privacy and safety

- No phone number, home address, student ID or date of birth anywhere.
- Email addresses obfuscated (al-folio option) to cut spam.
- EXIF/GPS stripped from all photos (§6).
- No analytics unless Pasin asks later.

---

## 8. Other settings

- `<title>` and social preview: "Pasin Buakhaw" + the one-line description from §5.1. Social preview image = profile photo.
- Favicon: simple monogram "PB" in `#455230` on `#EBEBD8`.
- Footer: "© 2026 Pasin Buakhaw · Built with al-folio". Keep al-folio's license credit as its license requires.
- Mobile first: every page must work at 375 px width; nav collapses to a menu.

---

## 9. Acceptance checklist (Claude Code: check every item before saying done)

- [ ] No al-folio demo content left (pages, posts, projects, news, bib entries, images).
- [ ] Nav order: About, Publications, Projects, Hobby, CV.
- [ ] About page shows bio text exactly as in §5.1.
- [ ] Publications: 7 entries, grouped by year, Pasin's name highlighted in all of them, legend for * and +.
- [ ] Every external link opens and is not a 404 (run a link checker, e.g. `lychee` or `htmlproofer`).
- [ ] Hobby index shows category filter and photo cards; each of the 4 categories has a placeholder post.
- [ ] Gallery include works and opens a lightbox.
- [ ] giscus loads on every Hobby post (and only there); reactions bar shows; signing in with a test GitHub account and reacting works; theme follows light/dark mode.
- [ ] No GitHub token or secret is committed anywhere in the repo.
- [ ] Image script strips GPS (verify with `exiftool` on one output image).
- [ ] Light and dark mode both readable; text contrast passes WCAG AA.
- [ ] Works at 375 px, 768 px and 1280 px widths (take screenshots and look at them).
- [ ] Site builds and deploys through the GitHub Actions workflow with no errors.
- [ ] All `TODO(Pasin)` items are listed in one place in the README so Pasin can fill them in.

---

## 10. What Pasin needs to provide (collect in README)

- GitHub username / repo name
- giscus setup: turn on Discussions, install the giscus app, create the `Hobby likes` category (Pasin does this in GitHub; Claude Code then fills in the IDs)
- Profile photo
- ACL Anthology author page URL, Google Scholar (if any)
- Exact months for news items marked TODO
- "Currently" box content
- Project images (KaiToM, SRS)
- KaiToM scene video file (optional)
- Real hobby posts and photos
- Updated CV PDF when it changes
