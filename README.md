# MEAIS: the AI-native service house

A 28-page static website for MEAIS / MEA IS LTD. The generated files are ready to serve directly; Python is needed only when editing and regenerating content. No Node dependencies or third-party browser scripts are needed for the site.

## Edit and check

```sh
python scripts/build_site.py
python tests/check_site.py
node --check assets/native.js
```

Edit `content/services.json`, `content/solutions.json` and `content/insights.json` for the main content. Shared templates and other page copy live in `scripts/build_site.py`. The visual system is in `assets/native.css`; progressive enhancement is in `assets/native.js`.

The project contains three flagship offers, four delivery studios, four foundation services, four illustrative workflows, an interactive methodology, insights and a local email-draft enquiry helper. No form data is submitted to a website backend.

## Film

`assets/film/meais-explainer.mp4` is an approximately 86-second narrated motion-graphic explainer with poster, English VTT captions and transcript. The script, expert editorial review, storyboard, render source and technical validation are in `docs/video/`.

## Hosting and review

The earlier README says merges to `main` redeploy on DigitalOcean. Keep the redesign on its review branch until approved. The referenced `.do/app.yaml` is not present in this checkout, so check actual platform settings before merging. Generated routes use directories with `index.html`; the canonical host remains `https://www.meais.co.uk`, and contact follows the current source at `salah@meais.co.uk`.

Do not point deployment at `docs`, `content` or `scripts`. Serve the generated website routes and referenced public assets. These directories contain source and review notes rather than visitor-facing pages.

## Before public release

Read `docs/project-plan.md`, `docs/brand-and-content-strategy.md` and `docs/research-and-claims.md`. Confirm proposed service scope and ownership, review film playback and brand pronunciation, and check layout and interactions in a real browser. Finish the pre-existing `privacy.html` placeholders with actual company information and practices. The new site does not link that incomplete notice as a finished legal document.

The site contains no fabricated client results, savings figures, certifications or partnership claims. Search ranking, AI citations, cost savings and conversions must be measured; they are not guaranteed.

## Launch and measurement

The main branch is authorised for publication. `assets/measurement-config.json` intentionally has no analytics ID and keeps the experiment disabled until a real account is configured and receipt is checked. See `docs/ab-test-plan.md`. `privacy/` and the compatible `privacy.html` alias describe the website implementation without fabricated company identifiers or retention periods.

## Open-source AI setup service

The approved service is sourced from `content/open-source-ai-service.json` and linked from the homepage, Foundations and related services. `content/ai-setup-checklist.json` supplies the supporting guide. Run `python scripts/build_ai_checklist.py` to regenerate the public PDF (requires reportlab); the checked-in PDF is served directly. See `docs/ai-setup-marketing-kit.md` for prepared launch copy and measurement limits.

## Bespoke diagrams and typography

`assets/diagrams.css` and `assets/diagrams.js` provide the visual refinements and progressive diagram interactions. Editable SVG source is in `scripts/diagram_assets.py`; the normal site build exports the standalone SVG files. Fonts are self-hosted in `assets/fonts` with OFL notices. Run `node tests/check_diagrams.mjs` for motion and interaction checks. See `docs/bespoke-diagram-design.md` for placements, responsive behaviour and verification limits.
