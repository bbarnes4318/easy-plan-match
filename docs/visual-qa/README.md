# EasyPlanMatch reconstruction — visual QA

Tested application revision: `da5741d7b70d2204b086bd38cdbd38e0320cf8ca`. Vercel deployment `dpl_CDrt5SkJhBu7WioYXYZn12qfmznt`: READY.

- [Desktop and mobile viewport comparison](desktop-mobile-viewport.webp)
- [Full desktop screenshot](desktop-full.webp)
- [Full mobile screenshot](mobile-full.webp)
- [Desktop lead form detail](form-detail.webp)

Screenshots are actual Chromium renders, scaled/compressed for transfer. No synthetic visual mockup. No personal data entered into screenshot captures. This QA documentation branch is separate from main.

## Executed checks

- Fresh npm ci, including self-hosted Inter preparation: pass.
- Existing npm test: five of five pass.
- JavaScript syntax checks for server and client: pass.
- Exact Vercel build command: pass.
- Real Chromium layout and image decoding at 1920×1080, 1440×900, 1366×768, 1280×800, 1024×768, 768×1024, 430×932, 390×844, 375×812, and 320×640: pass. No horizontal overflow. All form controls remain directly available without a wizard or modal.
- All contact inputs 54px high; consent 16px; submit at least 60px; desktop logo 244px wide.
- Browser validation: empty contact, missing agency and missing authorization correctly rejected. Selected plan and two agency permissions, required and optional authorization, synthetic submission, and confirmation: pass. Information route and FAQ interaction, six legal routes: pass. Server-side authorization and revocation covered by npm test.
- Marketing and consent text plus input attributes compared against original form: unchanged. App client logic unchanged; server changes limited to additional asset routes. No live delivery enabled.

## Contrast measurements

| Foreground | Background | Ratio | Threshold |
|---|---|---:|---|
| graphite | white | 15.46:1 | AAA text |
| graphite | porcelain | 14.55:1 | AAA text |
| graphite | pale | 13.45:1 | AAA text |
| graphite | soft | 12.48:1 | AAA text |
| aubergine | white | 14.20:1 | AAA text |
| aubergine | porcelain | 13.37:1 | AAA text |
| aubergine | soft | 11.47:1 | AAA text |
| aubergine | lavender | 9.07:1 | AAA text |
| violet | porcelain | 5.95:1 | AA text |
| interactive | white | 7.91:1 | AAA text |
| interactive | porcelain | 7.45:1 | AAA text |
| interactive | pale | 6.89:1 | AA text |
| interactive | soft | 6.39:1 | AA text |
| muted | white | 6.80:1 | AA text |
| muted | porcelain | 6.41:1 | AA text |
| white | aubergine | 14.20:1 | AAA text |
| white | dark | 16.40:1 | AAA text |
| white | muted | 6.80:1 | AA text |
| porcelain | aubergine | 13.37:1 | AAA text |
| lavender | aubergine | 9.07:1 | AAA text |
| error | errorSurface | 7.34:1 | AAA text |
| border | white | 3.44:1 | 3:1 non-text |
| border | porcelain | 3.24:1 | 3:1 non-text |

Contrast calculations are for actual specified color values, not a complete WCAG conformance audit. Actual browser zoom and screen-reader certification are not verified. Complete consent remains below the fold, consistent with the independent hero architecture. Existing legal drafts and agency authorizations require review. Material redesign and photo should be included in carrier/CMS review; no CMS approval is represented.
