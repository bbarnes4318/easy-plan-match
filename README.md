# EasyPlanMatch — working review application

Run locally on Node.js 20+ (no npm dependencies):

```sh
npm start
```

Open http://127.0.0.1:3000/ in a browser on the same computer. Click **Use synthetic test details**, optionally edit the reserved test phone last two digits, select the named fictional recipient permission, and submit. The confirmation page provides access to test consent withdrawal. Information-only path does not transmit data.

**No production mode exists.** Do not deploy this on a public domain or collect real information. The server rejects real names, non-reserved phone numbers, unauthorized recipient IDs and live endpoints. Review data is encrypted in memory and disappears at shutdown. No buyer integration, TrustedForm/Jornaya, persistent consent storage or carrier authorization is present. The privacy and terms pages are explicitly review drafts.

## Tests
`npm test` runs HTTP API tests. `python tests/browser.py` uses Python Playwright + Chromium to render exact page markup/assets and test client validation. In the creation environment Chromium policy blocked direct URL navigation; API and markup tests therefore ran independently. Browser screenshots and measurement report are included. Full end-to-end testing, axe, screen reader and Lighthouse are outstanding.

## Contents
- `site/`: responsive HTML, CSS, browser JS, supplied wordmark cropped to remove transparent padding.
- `server.mjs`: local HTTP server, review-only submission, idempotency, duplicates, encryption, revocation, legal and educational pages.
- `docs/`: regulatory matrix and carrier/HPMS preparation checklist, authorization manifest example, test logs and viewport results.
- `screenshots/`: initial viewport and full-page views at seven resolutions.

Design uses a typography-led hero, sampled electric blue (#0014E3) and near-black (#0A0A0A), no stock imagery. Email is optional, telephone required for requested callback. Manual live contact only in the test consent. No fake plan counts or SMIDs. See `docs/compliance-review.md` for remaining release blockers.

## Vercel protected review deployment
Import this repository as an **Other** framework project. The `vercel.json` supplies the build and routing configuration. Add `REVIEW_PASSWORD` (at least 16 characters) as a secret environment variable for the Preview environment before deployment. Sign in with username `review` and that password. Without the password, the site fails closed with HTTP 503. Keep Vercel deployment protection on, do not attach the production domain, and do not enter real consumer data. The Node function uses the same synthetic-only validation; in-memory test records can disappear on a cold start or be unavailable across function instances, so the hosted review does not guarantee idempotency or withdrawal persistence. Local tests remain authoritative for the in-process demonstration; hosted smoke testing remains required. No live mode is implemented.
