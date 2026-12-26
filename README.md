# gullseye-rest

Public intro site for the game **Gullseye / 물새포 궁사** — a flat, static website (no server, no
framework, Python 3.8+ standard library only) served from GitHub Pages at
**https://gullseye.ipe.rest**.

The game itself is in development and has not been released. The site is its home page: what the
game is, how to play, the journal, and contact. Text is available in **12 languages**.

## Pages

- Landing page (game intro, screenshots, at-a-glance facts, latest journal posts)
- Journal — list, individual posts, and an RSS feed (`/journal/feed.xml`)
- How to Play, Contact
- Privacy Policy and Terms of Use (shared, linked from `ipe.rest`)

Every page exists in all 12 languages with a language switcher and a homepage language detector:
English (`en`), 한국어 (`ko`), 日本語 (`ja`), 繁體中文 (`zh-Hant`), Español (`es`), Português
(`pt-BR`), Français (`fr`), Deutsch (`de`), Bahasa Indonesia (`id`), ไทย (`th`), Tiếng Việt (`vi`),
Türkçe (`tr`). English lives at the site root; every other language lives under `/<lang>/`.
English and Korean are written by hand; the other ten are AI translations.

## Layout

```
games.json                 the ONE place the game name, domain, operator and language list live
CNAME                      must equal games.json "domain"
index.html                 generated: landing page (English)
ko, ja, ... (folders)      generated: one folder per non-English language (/<lang>/index.html, /<lang>/play/, ...)
journal/, play/, contact/, releases/, 404.html   generated pages
sitemap.xml, robots.txt, llms.txt                generated
assets/                    site.css, site.js, ipe-lang.js, logo/favicon SVGs, hero/shot webp, icon/og-image PNGs
content/i18n/<lang>.json   all UI strings for one language
content/pages/<lang>/      contact.md, play.md (non-en/ko pages carry "translation_of: en|ko")
content/journal/<slug>.<lang>.md   journal post sources (all 12 languages)
scripts/                   build_site.py, check.sh, check_sitemap.py, kit_lock.py, indexnow.py
tests/                     unittest suite (run by scripts/check.sh)
vendor/ipe_web_kit.lock    pinned private kit lock (the kit source is never committed)
vendor/ipe_web_kit/        the checked-out kit (git-ignored; installed before a run)
geo.json                   geo-check config
.github/workflows/deploy.yml   GitHub Pages deploy
```

## Viewing it locally

The generated pages are plain HTML, so any static file server works:

```
python3 -m http.server 8000
# then open http://localhost:8000/
```

To regenerate every page after editing `content/`:

```
python3 scripts/build_site.py
```

`scripts/build_site.py` reads `games.json` and `content/` and writes the pages, `sitemap.xml`,
`robots.txt` and `llms.txt`. `--check` (without writing) validates the sources instead.

## Checks

The green gate to run before committing:

```
bash scripts/check.sh              # kit lock + sources + tests + build-is-up-to-date + sitemap + geo
bash scripts/check.sh --all-langs  # the same, and additionally require every language for every page
```

It must print `GREEN`. The sub-checks are:

- `python3 scripts/kit_lock.py check` — `vendor/ipe_web_kit/` matches `vendor/ipe_web_kit.lock`
- `python3 scripts/build_site.py --check` — validates sources (add `--require-all` for all languages)
- `python3 -m unittest discover -s tests -q` — the unit tests in `tests/`
- a rebuild into a temp copy, diffed to prove the committed pages are up to date
- `python3 scripts/check_sitemap.py` — sitemap consistency
- `PYTHONPATH=vendor python3 -m ipe_web_kit.geocheck . --config geo.json` — geo/content check

### Installing the private kit

`ipe_web_kit` is a private kit, pinned by `vendor/ipe_web_kit.lock` (tag + commit + manifest hash).
Only the lock is committed; the kit source never is. Install the pinned copy before building:

```
python3 scripts/kit_lock.py sync --kit ~/Developer/ipe_web_kit
```

## Build and deploy

Deployment is automatic: a push to `main` runs `.github/workflows/deploy.yml`, which installs the
pinned kit, runs `bash scripts/check.sh`, assembles the site (repo root minus the build-time-only
`content/`, `scripts/`, `tests/`, `vendor/`, `games.json` and `*.md`), and publishes to GitHub Pages.
The custom domain `gullseye.ipe.rest` is set by `CNAME` (and must match `games.json`'s `domain`).

## License and copyright

Site content, art and code © 2026 ipe Studio (Davy Kim). All rights reserved; this repository is not
offered under an open-source license.
