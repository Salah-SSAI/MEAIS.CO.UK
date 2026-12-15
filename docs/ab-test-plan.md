# Homepage CTA experiment

## Status

Prepared but disabled until the owner supplies an actual analytics measurement ID and event collection is verified. There is no fabricated winner, conversion uplift or traffic result. The published default is the control copy.

## Predefined test

- Hypothesis: a concrete time-saving benefit in the hero CTA attracts more useful workflow enquiries than the generic first-workflow wording.
- Experiment ID: `homepage-cta-v1`.
- Control: **Find your first workflow**.
- Variant: **Find where AI can save time**.
- Allocation: 50/50 among visitors who accept optional analytics, stable on that browser while its local storage remains available. No test assignment or analytics collection before consent. Non-consenting visitors receive the control and are outside the measured cohort.
- Change only the homepage hero CTA. Keep the destination, content, navigation and form unchanged.

## Measures

Primary practical measure: email-link intent per exposed user, reported separately from actual qualified enquiries. Secondary: hero CTA clicks, email-draft preparation and film plays. Preparing a draft or clicking mailto is not proof of a sent email or qualified lead. Reconcile actual inbound enquiries separately.

Events: `experiment_exposure`, `hero_cta_click`, `contact_email_click`, `email_draft_prepared`, `film_play`. Parameters contain the experiment ID, variant, page path and limited CTA location only. No form contents or visitor-supplied values are transmitted by the custom measurement code.

GA4 needs the corresponding custom definitions for experiment_id and variant; disable enhanced measurement features that might collect form interactions or URL query parameters. Verify these in the actual property before enabling the experiment.

## Run and decision rules

Use a fixed analysis period of at least two complete weeks, including weekdays and weekends. Export baseline data and calculate the sample requirement before starting. As a planning illustration only, detecting a change from 5% to 7% with a two-sided 5% significance threshold and 80% power requires approximately 2,211 observations per arm under an independent-observation normal approximation. That is not MEAIS's observed baseline. Actual visitor/session dependence and the chosen primary metric must be considered.

Do not declare a winner after a few clicks, stop on the first favourable result, or call an underpowered test a tie. Check allocation, event definitions and sample quality. Report the effect estimate, uncertainty and the limits of the consenting-visitor cohort. If traffic is too low, gather enquiry feedback and improve obvious usability problems without claiming statistical proof.

## Configuration

Set the verified public GA4 ID in `assets/measurement-config.json`. Test event receipt with the property owner; then set experiment.enabled to true. This is an explicit release of collection rather than an ID invented in code. The site asks for optional analytics consent before loading GA4. Configure and review the actual property's collection settings before activation.

The rest of the website can be published independently while measurement access is pending. Windsor.ai can connect existing GA4 and Search Console reporting; connecting it does not create an analytics property or install a tag automatically.
