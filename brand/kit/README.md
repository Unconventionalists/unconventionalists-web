# Unconventionalists — Brand Assets (v1.1, November 2026)

Everything here is also served from the website, so any file can be linked
directly: https://unconventionalists.com/brand/kit/<folder>/<file>
(for example https://unconventionalists.com/brand/kit/01-marks/badge-c1-slate.svg).
Full set as one download: https://unconventionalists.com/brand/kit/unconventionalists-brand-kit-v1.1.zip
(v1.0, 21 Oct 2026, stays at its old address for anything that links to it).

The rules for using all of this are in the Brand Guidelines v1.1 (05-guidelines, or
https://unconventionalists.com/brand/guidelines.html). Short version: Slate #343A46, Butter
#EDD9A3, Paper #F6F2E9, Ink #1A1D23. Libre Caslon Text for statements,
Figtree for everything else. Dark sections move, light sections are for reading.

## Which file to use

| Need | Use | Notes |
|---|---|---|
| The logo, almost everywhere | `01-marks/badge-c1-*` | C1 is the primary mark: rocket in a ring. `-slate` on light backgrounds, `-butter` or `-on-slate` on dark. |
| Logo next to the company name | `02-lockups-wordmark/lockup-horizontal-*` | Headers, email signatures, documents. |
| Logo above the company name | `02-lockups-wordmark/lockup-stacked-*` | Covers, squares, social avatars with text, merch. |
| Name only | `02-lockups-wordmark/wordmark-*` | When the mark is already on the page. |
| "an Unconventionalists company" | `02-lockups-wordmark/endorsement-*` | Our own endorsement line (rocket, Figtree, no number), for our pages about our ventures. |
| A venture's endorsement, on the web | `02-lockups-wordmark/unconventionalists-word.svg` | Our name alone, outlined, in currentColor. Set it at a height of 1.476em with `vertical-align: -0.312em`; "an", "company" and the number stay live text in the venture's face. The guidelines' section 10. |
| A venture's endorsement, as one file | `02-lockups-wordmark/make_endorsement.py` | Draws the whole line outlined, with the venture's face, number and colour: `python3 make_endorsement.py --face Venture.ttf --number 1 --colour "#5b6170" --out line.svg` (needs fonttools and uharfbuzz). |
| Rocket on its own | `01-marks/rocket-e11-*` | Illustration and motion, not a logo substitute. `-medium` is the simplified cut for under ~40px. |
| Secondary mark (gear ring) | `01-marks/badge-a3-*` | Internal, engineering and process contexts. Never alongside C1 at the same size. |
| Favicon / app icon | `03-icons-social/` | `favicon.svg`, `favicon-32.png`, `apple-touch-icon.png` (180), `icon-192.png`, `icon-512.png`. |
| Link preview image | `03-icons-social/share.png` | 1200×630, for Open Graph / Twitter cards. |
| Fonts | `04-fonts/` | `.ttf` to install on a computer (Word, Keynote, Canva); `.woff2` for websites (Latin subsets, already in use on unconventionalists.com). Both under the SIL Open Font License. |

## Formats

- **SVG** is the master: infinitely scalable, tiny, and the right choice for web,
  Figma, Canva, Illustrator and print. Text in the lockups is outlined, so no font
  is needed to render them.
- **PNG** is for places that can't take SVG (Google Slides, email clients, some
  print shops, social uploads). Marks are 1024px square, lockups 2400px wide, all
  with transparent backgrounds except the `-on-slate` / `-on-butter` variants.
- Need another size or colour? Export from the SVG rather than scaling a PNG up.

## Colour variants

| Suffix | Mark colour | Background | Use |
|---|---|---|---|
| `-slate` | Slate | transparent | the default, on Paper or white |
| `-black` | pure black | transparent | one-colour print, stamps, engraving |
| `-white` | pure white | transparent | over photography and dark non-brand colours |
| `-butter` | Butter | transparent | on Slate or very dark backgrounds |
| `-paper-butter` | Butter mark, Paper text | transparent | lockups for dark backgrounds |
| `-on-slate` | Butter on Slate | Slate filled | self-contained tile, e.g. avatars |
| `-on-butter` | Slate on Butter | Butter filled | self-contained tile, light |

## Don't

- Don't recolour the marks outside the palette, add gradients, shadows or outlines.
- Don't rotate the rocket in a static logo (it lifts off in motion only).
- Don't set the company name in another typeface; use the wordmark files.
- Don't put the mark and the gear badge side by side.
- Don't stretch a PNG. Use the SVG.

Source of truth: https://github.com/Unconventionalists/unconventionalists-web (brand/).

## Changes

- **v1.1, 19 Nov 2026:** the endorsement's mark is the rocket (medium cut), not C1, with the venture's number; the
  outlined word and the endorsement script added to 02; guidelines v1.1 (a Ventures chapter, ventures may have their own
  lines, colour-pair contrast figures corrected, "Ltd" taken out until the company is registered) in 05.
- **v1.0, 21 Oct 2026:** the first kit.
