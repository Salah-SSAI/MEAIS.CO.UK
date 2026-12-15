# Validation and handoff

## Completed

- `python scripts/build_site.py`: 25 generated static pages.
- `python tests/check_site.py`: local file links, fragments, ARIA control targets, single H1, unique metadata, structured JSON, media controls, caption header and sitemap consistency passed.
- `node --check assets/native.js`: syntax passed.
- `node tests/check_interactions.mjs`: actual enhancement script executed against a minimal DOM adapter; workflow selection, methodology selection, local email draft creation, encoded input and clipboard failure fallback passed. This is event-logic validation, not a real-browser test.
- `git diff --check`: passed.
- Initial film: H.264 video and AAC audio; 1280×720; 85 seconds. The revised film uses a new voiceover and 24 fps; current media details are recorded in `assets/film/metadata.json` and `docs/video/validation.md`. Full decode check passed during production. Poster visually inspected. Caption timing derives from the final narration transcription.

## Limits

The managed environment does not expose its browser-control tool in this session. Following the Sites preview guidance, no alternative browser runner or preview server was installed to bypass that limit. Desktop/mobile visual layout, full film listening, email-app handoff and screen-reader behaviour still need human/browser review.

No FTP upload, production-domain change or merge into main is included. The GitHub branch is the review artifact. The existing README indicates that merging main can redeploy DigitalOcean; the referenced deployment manifest is absent from this checkout, so the platform configuration must be confirmed before release.

## Content review priorities

The new website presents a proposed service architecture, not a history of completed client work. Confirm the capability and operating owner for each service. Add verified team and project evidence where available. Complete the existing privacy notice using actual business details and retention practices. Do not invent missing legal or commercial facts.

## Media editing

The final voiceover is `assets/film/narration.mp3`. `docs/video/script-final.txt` and `creative-review.md` contain the script and storyboard. To regenerate visuals, the renderer uses Python Pillow, ffmpeg and DejaVu fonts on Linux. Keep the final audio and caption times aligned if the narration changes.

## Measurement after release

Verify the domain in Search Console, inspect rendered pages and submit the working sitemap. Track relevant non-brand impressions and qualified enquiries. The local enquiry helper prepares an email and does not know whether the visitor sends it. Do not count preparation as a received lead. No ranking, savings or conversion result has been established by this work.
