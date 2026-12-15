# Project plan and delivery record

## Stage 1: understand and position

Reviewed the website in `Salah-SSAI/MEAIS.CO.UK`, its nine service areas, contact identity, deployment notes and the supplied strategy screenshots. Recommended retaining MEAIS with the descriptor “The AI-native service house”. The brand options and editorial decisions are in `brand-and-content-strategy.md`.

## Stage 2: structure the offer

Built three flagship offers, four delivery studios and four foundations. Wrote a distinct buyer problem, plain-language explanation, scope, outputs, measures and answers for each. Defined four illustrative business workflows. No results or client stories were invented.

## Stage 3: build the visitor journey

Implemented a 25-page static site: homepage; service directory; eleven service pages; workflow directory and four workflow pages; methodology; company page; contact; insight directory, two guides and film transcript. Every generated page has a unique title, description, preferred-host canonical and factual structured data.

The methodology diagram changes with the selected phase. The homepage workflow explorer changes the request, evidence, draft, review and linked detail page. Core content is also available on the individual pages without JavaScript. Mobile navigation uses native details/summary controls.

## Stage 4: write, review and produce the film

Completed an approximately 86-second narrated explainer with original motion graphics, a poster, captions and transcript. Final script, storyboard, editorial review, render source and technical checks are in `video/`. The film is optional to play and does not autoplay. The text website explains the proposition independently.

## Stage 5: validate and hand over

Run `python scripts/build_site.py`, `python tests/check_site.py`, and `node --check assets/native.js`. Validate the media with ffprobe and a decode check. Source is delivered to a separate GitHub branch and draft pull request because merging to main may trigger hosting deployment. No production FTP changes are part of this work.

## Stage 6: owner review before public release

- Confirm the proposed flagship packaging, delivery capacity, named operating roles and commercial scope.
- Play the whole film and approve voice, pronunciation and final visuals.
- Review desktop and mobile rendering and enquiry behaviour in a real browser. Automated source checks do not establish visual usability.
- Finish the existing `privacy.html` with the company's actual information and retention practices; it contains pre-existing placeholders. The new enquiry helper only prepares text locally and does not submit to a backend. That is not a substitute for a complete company privacy notice.
- Confirm hosting configuration: the old README mentions `.do/app.yaml`, but that file is absent from this checkout. Verify the actual DigitalOcean static-site settings before merging.
- Check live HTTPS routes, canonicals, sitemap and Search Console after deployment. Do not report traffic growth until measured.

## Stage 7: build genuine proof

Add a real team profile and a verified implementation example. Record the original task, baseline, data conditions, changes made and measured result. Review relevant impressions, email enquiries and qualified opportunities after release. The current material is a complete proposed website, not evidence that the new service packaging has already been delivered to clients.
