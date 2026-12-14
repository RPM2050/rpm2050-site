# RPM2050.com launch runbook

## Release
- Source: branch `eng02/bitterroot-preview` (fast-forward of `main`, no merge conflicts).
- Publish = fast-forward `main` to the release commit. GitHub Pages serves `main`; `CNAME` (rpm2050.com) is unchanged. No DNS change.
- After publish: load https://rpm2050.com on desktop and iPhone, check the hero, filters, links, video, photo credits, robots.txt, sitemap.xml.

## Rollback (kept before launch)
- Branch `rollback/live-before-v2-2026-12-14` = the live site before the makeover (main @ 75ae863).
- To roll back: fast-forward/force `main` back to that commit (owner approval), or restore `index.html` + `CNAME` from that branch.

## Search Console / indexing
- Ready on the site: canonical https://rpm2050.com/, meta description, Open Graph + Twitter card, JSON-LD Organization, robots.txt (allow all, sitemap line), sitemap.xml.
- Verification (no DNS change): add a URL-prefix property for https://rpm2050.com/ in Google Search Console, choose "HTML tag", send the `content="..."` value. It goes into `<head>` as `<meta name="google-site-verification" content="...">`, then press Verify and submit `sitemap.xml`.
- A Domain property would need a DNS TXT record - not part of this launch.

## Protected information
- Public files contain no financial records, personal data, account numbers or keys (checked).
- "Corporate login" opens the RPM Command Center artifact, which only Rob can open.
