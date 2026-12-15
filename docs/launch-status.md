# Production launch status

The owner explicitly authorised publication. Pull request #2 was merged into main as `0bddf1b9f015022f89a5b1f39bb60911ef1e2da1`. The updated site was then verified at **https://www.meais.co.uk/** using HTTP checks with a release query to avoid stale responses during rollout.

## Verified live

- All 26 intended HTML pages returned 200, their expected title and canonical, and one H1, without a meta noindex directive.
- robots.txt returned 200.
- sitemap.xml returned 200 and lists all 26 www canonical URLs.
- The privacy.html compatibility route returned updated content without placeholders.
- English VTT captions returned 200 with the correct media type.
- The film responded to a byte-range request with 206 and video/mp4; its served size matches the revised 2,410,756-byte file.

Detailed results are in `live-launch-verification.json`. These checks establish HTTP delivery and source consistency; they do not establish real-browser layout, Google indexing, rankings, traffic growth or conversions.

## A/B measurement dependency

The consent-gated analytics integration and homepage CTA experiment passed source and event-logic tests. They are intentionally **disabled** because no real measurement ID or reporting account was supplied. The site sends no analytics before configuration and opt-in. Configure the owner's actual account, verify event receipt and property settings, then enable the experiment. The full hypothesis, metrics, cohort limitations and decision rules are in `ab-test-plan.md`.

The optional Windsor.ai connection can provide access to existing GA4 and Search Console reporting after the user connects the appropriate accounts. It does not automatically create a measurement property, install tracking or verify Search Console.

## Next measurement steps

Verify the live domain and sitemap in the owner's Search Console property; inspect indexing and search queries; establish baseline relevant traffic and qualified enquiries. Run the predefined CTA test when collection is verified and enough real observations exist. Do not claim that an event-logic test is a visitor experiment or that a deployed website has already generated additional traffic.
