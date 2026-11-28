# MEAIS website (miaz)

Static website for MEAIS (MEA IS LTD). No build step: the files in this folder are served as they are.

## Hosting
DigitalOcean App Platform, static site, set up from `.do/app.yaml`. Every change merged into `main` redeploys automatically.

## Domain
meais.co.uk (and www.meais.co.uk). Point DNS at the DigitalOcean app as DigitalOcean shows after the domain is added.

## Known gaps
- `assets/hero-workspace.mp4` (hero background video) is referenced but not included; the still image `hero-workspace.jpg` shows instead.
- Site addresses use https://meais.co.uk; contact email stays sales@mea-is.com.
- privacy.html still has TODO placeholders (company number, postcode).
