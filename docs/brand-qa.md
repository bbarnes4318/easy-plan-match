# Aubergine & Lavender brand QA

Baseline GitHub commit: `0583c7624e48a5ccc17589f44dcb24761a19acea`.

- Exact supplied WebP copied byte-for-byte; SHA-256 `62a942d388b9f73c0465050a6ff17a1102cdde8b114b0f21f9b10ae1bd64e855`. Favicon is a transparent crop of the existing emblem, not a redrawn symbol.
- Centralized CSS palette, 18px form labels/input/consent, 60px primary buttons, porcelain hero, white form and navigation, dark aubergine process section, soft lavender footer. Selected states include native check/radio indicators. Original page text and form markup are unchanged except favicon link. Shared server layout gains favicon link and protected asset route only; JS, lead logic, agency identities, consent values and routing are unchanged.
- Existing hero is typography-led, so no new photography was introduced. No new visible review copy added. Existing legal/confirmation review-stage content and authorization gates are unchanged; not a CMS approval claim.
- `npm test`: 5 passing groups. `node --check` for server, adapter and app: pass. Configured build command: pass, dist/robots.txt produced. No separate lint script is configured.
- Chromium visual checks used actual HTML served by local Node fixture, with local CSS and logo inlined because this environment blocks browser localhost navigation. Form validation, plan/recipient selection, signature and optional permission, FAQ, information path, legal layout and focus checked. HTTP submission, invalid recipients, duplicates and withdrawal tested separately by Node API suite. Full deployed browser navigation and a comprehensive WCAG audit are not verified. 640px viewport is a reflow approximation of 200% zoom, not a browser zoom conformance test.
- All requested viewport widths had no horizontal overflow. All contact fields fit initial desktop viewports. Longer disclosures and full-size controls require vertical scroll to submit. Full form never uses internal scrolling or hidden disclosures.

## Measurements

| Viewport | Field bottom | Submit bottom | CTA height | Horizontal overflow |
|---|---:|---:|---:|---|
| 1920 × 1080 | 575px | 1642px | 60px | None |
| 1440 × 900 | 575px | 1642px | 60px | None |
| 1280 × 720 | 558px | 1643px | 60px | None |
| 768 × 1024 | 998px | 2065px | 60px | None |
| 430 × 932 | 1347px | 3096px | 60px | None |
| 390 × 844 | 1404px | 3334px | 60px | None |
| 320 × 640 | 1499px | 3735px | 84px | None |

## Contrast measurements

Calculated using WCAG relative luminance. Normal text AA threshold 4.5:1, AAA 7:1; meaningful control border threshold 3:1. Two unused low-contrast pairings are included as design guardrails, not as claims of compliance.

| Foreground | Background | Ratio |
|---|---|---:|
| graphite | porcelain | 14.55:1 |
| aubergine | porcelain | 13.37:1 |
| aubergine | white | 14.20:1 |
| graphite | white | 15.46:1 |
| muted | porcelain | 6.41:1 |
| muted | white | 6.80:1 |
| violet | porcelain | 5.95:1 |
| violet | white | 6.32:1 |
| violet | soft | 5.10:1 |
| aubergine | soft | 11.47:1 |
| graphite | soft | 12.48:1 |
| porcelain | aubergine | 13.37:1 |
| lavender | aubergine | 9.07:1 |
| white | aubergine | 14.20:1 |
| white | hover | 16.40:1 |
| white | muted | 6.80:1 |
| aubergine | lavender | 9.07:1 |
| aubergine | secondary-hover | 7.63:1 |
| error | error-surface | 7.34:1 |
| border | white | 3.44:1 |
| border | porcelain | 3.24:1 |
| border | soft | 2.78:1 |
| violet | aubergine | 2.25:1 |

Do not use violet text on aubergine or the form-border token as a meaningful control border on soft lavender. This design uses white/porcelain and lavender text on the dark section, and control borders on white.
