# RPM 2050 web brand system (shared by RPM2050.com and sister sites)

## Tokens (assets/rpm2050.css :root)
- Cream paper `--paper`, ink `--ink`, copper `--copper` / `--copperL`, charcoal header/footer.
- Company accents: `--c-sce --c-timber --c-trading --c-chalet --c-outfitters --c-media --c-tech --c-properties`.
- Type: Cormorant Garamond 500/600/500-italic (display, letter), Inter 400/500/600 (body, labels). Self-hosted, OFL (fonts/).

## Media pipeline
`python3 tools/make_media.py <src.jpg> <name> [--card x0,y0,x1,y1] [--widths 720,1200,2400]`
→ `img/photo/<name>-<w>.jpg|webp`. Never upscales. Cards are 800 px, 4:3.
Every image needs: alt text, a credit line, and a licence entry in img/credits.json.
Only owner photos, public-domain or CC-BY images with attribution. No AI or stock images presented as our property,
people or operations. Scenery on a company card is captioned as scenery.

## Components
- `.hd` header (solid on scroll, hides on scroll-down on phones; open menu covers full screen)
- `.hero` + `.slides/.slide.on` crossfade, `.hctl` pause/play + dots, per-slide `.credit`; reduced motion = still first slide
- `.co` photographic company card (`--acc`, `.st` status chip, `.pc` photo caption, `.kick`, `h3`, `.go`)
- `.mo/.mi` RPM in Motion (owner-approved entries only; `.draft` and `.concept` flags in preview)
- `.band` photo band with overlay, `.fd` founder layout with `.more` expander, `.values`, `.net` illustration, `.ct/.ctc` contact

## Reuse on another site
Copy assets/rpm2050.css + fonts/, override the accent token, keep the media pipeline and credit rules.

## Inquiries (today and later)
- Contact buttons carry `data-inquiry="general|partnership"`. Today they open the visitor's email app (nothing is sent until the visitor presses Send).
- Later, a connected inquiry form can attach to the same buttons and post into the RPM Command Center intake, without changing the page design.

## RPM in Motion
- Entries live in `content/motion.json` (id, date, title, body, photo, link, published). Only `published: true` entries appear.
- Rob approves each entry. Later the RPM Command Center can write this file instead of hand edits.
