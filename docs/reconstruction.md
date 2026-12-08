# Editorial website reconstruction

Baseline: 77357042501319e6717c0b8aa7a4114a69b45114. Hero is now independent of the complete conversion section. All existing form controls, initial selections, form text, marketing and legal language, client-side logic and backend authorization rules are preserved. Only visual presentation and asset-serving routes changed. No live leads or new analytics enabled. Existing authorization and CMS submission gates remain in place.

## Photography
SHVETS production, *A Happy Couple Looking at Each Other*, Pexels photo 8972296, https://www.pexels.com/photo/a-happy-couple-looking-at-each-other-8972296/. License: https://www.pexels.com/license/ (free website/marketing use subject to restrictions, including no implied endorsement). Locally hosted 1200×800 WebP sourced from Pexels CDN; Git blob 28782a2f51c317eb9558025bae399f172e7996f3. Not a customer testimonial.

## Logo
Original supplied WebP retained. Cleaned raster uses connected-component alpha cleanup, tight crop and antialiased Lanczos resize to 1200px; original brand geometry and intended colors retained. No vector artwork claimed. Dark variant, social sharing asset and emblem favicon derived from original. Light footer deliberately retains the original colored wordmark.

## Review
Five existing API test groups passed locally; original form text and all input attributes matched exactly; Vercel build command passed locally. Browser QA and deployment status must be recorded separately against this revision. Older brand QA and viewport logs are historical, not evidence for this reconstruction. Visual changes and photo must be included in carrier/material review; no assertion of CMS approval.