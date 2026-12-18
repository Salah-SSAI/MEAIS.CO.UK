# MEAIS: bespoke diagrams and visual refinement

## Design review and direction

The earlier site used a repeated box-and-connector pattern. The revision gives the service architecture a more deliberate visual language: ink/navy fields, cool white surfaces, restrained metallic-gold rules, fine borders and editorial typography. DM Sans supports readable interface/body copy; Instrument Serif provides an expressive headline and quotation treatment. Font files are self-hosted, with their Open Font License notices included in assets/fonts.

This is a refinement of the existing MEAIS identity. The brand name, logo, approved services, film and contact details remain consistent with the existing business.

## Custom diagram placement

| Diagram | Placement | What it explains |
|---|---|---|
| Knowledge to action | Homepage hero and Managed AI Agents | Approved documents, records and rules feed context; an agent prepares work; human review precedes an authorised action |
| Company Brain architecture | Company Brain page | Owned sources, identity/access rules, relevant evidence and referenced answers |
| AI deployment stack | Open-Source AI Setup & Support | Suitable environment, runtime/model, interface/access and an ongoing operating plan |
| Delivery loop | Our approach | Assessment, test evidence, controlled integration, operation and a feedback path for improvement |

The SVG artwork is generated from editable source in scripts/diagram_assets.py. Standalone versions are exported to assets/diagrams. The drawings are illustrative service designs, not live product interfaces or proof of deployed client systems.

## Interaction and motion

- Stage buttons update the selected diagram emphasis and its plain-language explanation.
- Animated path traces illustrate information/action flow. The stack uses subtle layer movement.
- Motion pauses outside the viewport and while the document is hidden.
- Each diagram has a pause/play control. System reduced-motion preferences disable animation and are reflected in the control.
- No automatic text cycling, artificial metrics or simulated live task logs are used.
- Small screens receive readable vertical stages; they do not rely on shrinking diagram labels into unreadable text.
- SVG titles/descriptions and visible text provide the explanation independently of motion.

## Checks and limits

All four exported SVGs were rendered with Inkscape and visually inspected. Overlong labels and methodology spacing were corrected during review. The website checks validate all 28 generated pages, local assets, SVG XML, headings, metadata and sitemap consistency. Event-logic tests exercise selection, captions, viewport handling, pause/play, reduced motion and hidden-document handling. Existing workflow/contact checks still pass.

The managed environment does not expose its browser-control tool. These checks therefore do not constitute a full real-browser visual or screen-reader audit. Live HTTP delivery and expected component markup are checked after publication. No visitor or conversion improvement is inferred from the visual redesign.
