# EasyPlanMatch | CY2027 review and release dossier
**Research date:** December 8, 2026. **Status:** review only; not approved, not a legal opinion. No live traffic or personal data permitted.

## Regulatory matrix
| Area | Classification / source | Implementation and remaining obligation |
|---|---|---|
| CY2027 effective dates | Federal; CMS-4208-F3/CMS-4212-F; 91 FR 17384 (April 6, 2026) | New marketing/communications provisions apply to CY2027 materials from October 1, 2026. November 25, 2026 proposed rule is not a final CY2027 requirement. |
| Lead provider/TPMO | Federal; 42 CFR 422.2260, 423.2260 | Compensated lead generation in enrollment chain falls within TPMO definition. Confirm actual operator and downstream arrangements. |
| Material classification | Federal; 422.2260, 422.2261, 422.2262; parallel Part D | Benefit-neutral draft likely communication on content prong; intent and entire campaign must be reviewed, including ads, downstream scripts and linked pages. Carrier must determine applicable submission/disposition and SMID exceptions. |
| Accurate identity and non-government affiliation | Federal; 422.2262, 423.2262; 42 USC 1320b-10 | No government marks, no endorsement claims, independent-service disclosure. Verify actual legal operator and any required prescribed language. |
| Future contact | Federal; 422.2274(g)(3), 423.2274(g)(3) | Above-field future licensed-agent contact notice. Transfer-specific disclosure applies to applicable call transfers, which are not implemented here. |
| Data sharing | Federal; 422.2274(g)(4), 423.2274(g)(4) | Separate unchecked recipient authorization and server enforcement. Only fictional test recipient implemented. Real operator and each recipient legal name and approved wording required. Live multi-recipient selection, service area routing and recipient authorization records remain to implement. |
| TPMO standardized disclaimer | Federal conditional; 422.2267(e)(41), 423.2267(e)(41) | Applies to selling TPMOs representing more than one plan organization/sponsor. Confirm application to this lead-only page via contracts and carrier review. If required, use exact prescribed variant, correct attributed plan/organization counts and prominent website placement. No invented counts or claim of selling plans. CY2027 sales-call timing is before benefits discussion; downstream requirement, not a website substitute. |
| TCPA | Federal; 47 CFR 64.1200; FCC August 29 2025 rule correction | Manual live calls only in test authorization, no real contact or automation. Determine applicability, DNC, contact hours, permission expiration, opt-outs and state rules. Separate approved automated/prerecorded/artificial voice and SMS consent required where applicable; never infer it from CMS data-sharing authorization. FCC 2023 one-to-one rule vacatur does not repeal CMS recipient-specific requirement. |
| Additional plan disclosures | Federal conditional; 422.2267 / 423.2267 | No plan-benefit claims. Carrier must determine federal contracting statement, plan availability, counts, hours, TTY and other required text. Official Medicare phone and TTY included. |
| Calls and appointments | Federal; 2027 amendments to 422.2264, 422.2274(g)(2)(ii), Part D parallels | Downstream marketing/sales recordings at least six years; audio first three years, audio or complete accurate transcript thereafter. Scope of Appointment applies to personal marketing appointments. No calls made by application. |
| State privacy and insurance | State-specific | Not verified for all jurisdictions. Counsel must evaluate privacy sale/share opt-outs, sensitive/health data, telemarketing, registration, referral and licensing restrictions, retention and rights workflows. |
| Carrier/buyer controls | Contract-specific | Obtain written approval, authorized recipients, geographic methodology, applicable disclaimer, lead fields, consent wording, allowed channels, DNC, delivery and vendor evidence requirements. |
| TrustedForm/Jornaya | Contract-specific evidence controls | No vendor code or certificates generated. Obtain official account-specific Certify snippet and approved privacy/vendor terms; verify and retain authentic certificate server-side, bind to session/submission; implement Jornaya only if required. |
| Accessibility and performance | Conservative implementation target, WCAG 2.2 AA / Core Web Vitals | Labels, keyboard-focus styles, no horizontal overflow at seven sizes. No full axe, screen reader, Lighthouse or production Web Vitals audit performed. |

## Primary sources
- CMS final rule fact sheet (April 2, 2026): https://www.cms.gov/newsroom/fact-sheets/contract-year-2027-medicare-advantage-part-d-final-rule
- Official final rule (April 6, 2026): https://www.govinfo.gov/content/pkg/FR-2026-04-06/html/2026-06600.htm
- CMS marketing guidance: https://www.cms.gov/medicare/health-drug-plans/managed-care-marketing
- Definitions: https://www.law.cornell.edu/cfr/text/42/422.2260
- General communications: https://www.law.cornell.edu/cfr/text/42/422.2262
- Standardized disclaimer: https://www.law.cornell.edu/cfr/text/42/422.2267
- TPMO oversight: https://www.law.cornell.edu/cfr/text/42/422.2274 and https://www.law.cornell.edu/cfr/text/42/423.2274
- TCPA: https://www.law.cornell.edu/cfr/text/47/64.1200
- FCC correction: https://www.govinfo.gov/content/pkg/FR-2025-08-29/html/2025-16641.htm
- TrustedForm: https://support.activeprospect.com/hc/en-us/articles/44098177422996-TrustedForm-Certify

## Carrier and HPMS preparation checklist (not a submission)
1. Confirm contracting legal entity, DBA, mailing address, contact and privacy-rights channel. Verify carrier/FDR relationships, downstream agency identifiers, licenses and service areas.
2. Determine communications vs marketing classification for exact URL, content and full campaign. Record rationale, carrier authorizations, applicable HPMS disposition, actual assigned SMID if required, approved domain/version and effective date. No SMID shown in this build.
3. Supply exact approved form disclosure and consent per named recipient, allowed contact methods and state-specific language. Confirm whether standardized TPMO and federal contracting disclosures are necessary and obtain the correct approved text/counts.
4. Provide final privacy policy and terms, actual sale/share and compensation practices, data flows, vendor list, retention and consumer-rights processes.
5. Review provided initial/full-page screenshots and viewport measurements. Re-render after approved text or recipient changes; longer consent may push CTA below fold, never hide required language.
6. Implement authenticated persistent lead storage, managed encryption keys, approved retention/deletion, audit integrity, consent version locking, recipient-specific dispatch, acknowledgment/retries, DNC and revocation propagation, secure delivery, signed configuration and actual evidence verification. Validate actual NetEnroll/HoppWhistle API contract; none supplied or connected here. No real delivery endpoint exists.
7. Run production integration, security, accessibility, performance and cross-browser tests and obtain written sign-offs. Do not publish until all required approvals are recorded.

## Technical boundary
The app deliberately refuses MODE=production and binds to loopback. It accepts synthetic Test Consumer records only, requires a reserved test telephone and optional example.com email, records consent in encrypted volatile memory, and never transmits to third parties. A test withdrawal token demonstrates revocation only; it is not a real consumer service. No live integration or compliance certification is claimed. Source IP and request origin are used only for local rate/origin checks. Browser navigation blocked by sandbox policy, so screenshots use exact HTML/CSS with assets inlined, and client validation is exercised separately from real HTTP API tests.
