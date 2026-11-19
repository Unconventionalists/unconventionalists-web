# Unconventionalists — website

Source for [unconventionalists.com](https://unconventionalists.com), the parent-company site. This repo is public:
nothing private goes in it.

- Static files, no build step, no dependencies: `index.html` (the home page), `log/` (every log entry and the RSS
  feed), `brand/` (the guidelines, the marks and the brand kit), `v1/` (the first site, kept for reference), the icons
  and `share.png`.
- Served by GitHub Pages from the `main` branch. `CNAME` sets the custom domain.
- Fonts are self-hosted in `fonts/` (Libre Caslon Text and Figtree, both under the SIL Open Font License; see
  `fonts/README.md`). The downloadable guidelines in `brand/kit/05-guidelines/` load them from Google Fonts so they
  work away from the site, and `v1/` is kept as it was.

To change the site, edit the files and push to `main`: a push to `main` is a deploy, and Pages redeploys in about a
minute.


## Versions

- `index.html` — v2, live from 7 Oct 2026 (slate/butter/paper, Libre Caslon Text + Figtree, lift-off hero).
- `v1/` — the first site (olive/blueprint), kept for reference.
- `brand/` — marks, the guidelines (v1.1, `brand/guidelines.html`, not indexed) and the brand kit (`brand/kit/`, the
  v1.0 and v1.1 zips).

## Log

Entries live in `log/entries.json`. To add one:

    python3 scripts/add_entry.py "Title." "First paragraph." "Second paragraph." --about "Venture 01"
    git add -A && git commit -m "Log 003" && git push

`add_entry.py` appends the entry and runs `scripts/build_log.py`, which rewrites the Log section of `index.html` (latest three), `log/index.html` (every entry) and `log/feed.xml` (RSS). Dates default to today; pass `--date 2026-10-08` to override. Simple HTML (`<i>`, `<a>`) is allowed in titles and paragraphs. Nothing else needs touching; the site is live about a minute after the push.
