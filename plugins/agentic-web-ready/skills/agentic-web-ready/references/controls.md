# Controls and applicability

Use the following weights for the independent readiness score. A control can be N/A only with an explicit reason; unknown remains in denominator. P0 failures or unknowns mean release gate is blocked/unverified even with a high score. A score is not a platform certification.

| ID | Weight | Applies | Evidence / acceptance |
|---|---:|---|---|
| D1 | 10 | Public | Canonical HTTPS URLs return expected status; indexable pages render meaningful content; redirects, noindex and canonical consistent; no unintended blocking. Inspect HTML and response headers. |
| D2 | 8 | Public | Sitemap includes only canonical indexable URLs; robots rules intentionally allow desired search crawlers and exclude inappropriate paths; verify OAI-SearchBot separately from GPTBot training policy. |
| D3 | 7 | Public | Unique descriptive titles, meta descriptions, headings, links, language, canonical, appropriate hreflang and social previews; test representative routes. |
| D4 | 9 | Public | Useful original factual content, clear identity, contact, relevant expertise, references and dates when justified; visible facts match structured data; no invented trust signals. |
| D5 | 8 | Public | Valid relevant JSON-LD (Organization, LocalBusiness, Product/Offer, BreadcrumbList or other applicable types); accurate visible values; escape serialized untrusted values; no misleading markup. |
| D6 | 6 | All web | Semantic HTML, labels, keyboard navigation, focus, accessibility, mobile layout; core flows work for humans; measure performance on representative pages, target CWV LCP <=2.5s, INP <=200ms, CLS <=0.1 at p75 when field data exists. |
| D7 | 5 | Public | Search Console or equivalent monitoring plan, referral and conversion analytics where permitted; respect consent; report actual data separately from proxy metrics. |
| A1 | 8 | Public actionable | Agent-access policy intentional; signed/trusted traffic validated as applicable; existing WAF/auth maintained; browser journey tested without bypassing CAPTCHA or access controls. |
| A2 | 10 | MCP valuable | Relevant tools with clear descriptions, typed inputs/outputs, live domain services, errors, protocol/SDK version compatibility, discovery and tool calls tested. |
| A3 | 8 | WebMCP valuable | Feature detection, HTTPS, framework lifecycle cleanup, same-origin by default, shared domain logic, human fallback and browser compatibility tests. |
| S1 | 10 | All | P0: secrets, PII, auth, tenant isolation, least privilege, validation, rate limiting, safe logs and threat model verified for actual scope. |
| S2 | 7 | Actionable | P0: explicit consent for consequential actions; server-side auth, idempotency, retries, audit, CSRF/origin safeguards as relevant, negative tests. |
| C1 | 5 | Retail | Authoritative catalog/variants, stable IDs, current price/currency/stock, region, policies; feed validated against current schema if eligible; distinguish preparation from submission. |
| C2 | 7 | Transactions | P0: sandbox checkout totals, availability, taxes/freight, payment provider compatibility, token safety, consent and recurring terms, duplicate prevention, refund/cancellation. |
| C3 | 4 | Commercial | Business identity, current market and platform eligibility documented; only verified registrations marked complete; no claims of official approval without proof. |

Score = 100 * sum(weight × status factor)/sum(applicable weights). Pass=1, partial=0.5, fail=0, unknown=0. N/A excluded. Coverage = weight of applicable controls assessed as pass/partial/fail divided by total applicable weight. If denominator is 0, report N/A. Scores and coverage must be reported together. P0 fail => blocked; P0 unknown/partial => not verified; all P0 pass => no identified critical blocker (not a launch approval). All other unknowns remain visible. Suggested independent maturity: <50 foundational; 50–74 developing; 75–89 advanced; >=90 strong, subject to gates and coverage.

## Profiles

- Public landing/content: D1–D7, S1, C3 if commercial; A1/A2/A3/S2 only when meaningful interactive flows exist. No fake checkout or product schema.
- Local services: accurate location/service area, hours, contact and qualifications; local listings if applicable; tools for public service lookup and availability only when real data exists. Appointment requests and confirmed bookings are different.
- SaaS: index only marketing/docs pages; protect app, admin, private tenant and account routes. MCP may expose authorized domain actions; subscription checkout only if genuinely supported.
- Retail/marketplace: product/variant canonical strategy, prices, inventory, shipping, returns, feed and checkout. Marketplace sellers must have independent authorization and accurate attribution.
- Private/internal: do not open for crawler access; apply security and applicable accessibility and agent tools within authorization boundaries. No public SEO or merchant onboarding unless separate public surface exists.
- Regulated sectors: check platform policies and jurisdiction, e.g., OAB for Brazilian legal services, LGPD for personal data. Do not assume advertising, booking, sale or lead collection is permitted because a website is indexed.

## Implementation notes

Prefer SSR/SSG or verified crawlable HTML when appropriate, not a forced framework migration. Keep metadata synchronized with the real content source. Use canonical/hreflang only for genuine variants; robots.txt is advisory, not a privacy boundary. Avoid inventing schema types or publishing placeholder production URLs. `llms.txt` is optional/experimental, not a Google or OpenAI eligibility requirement; no guarantee of ingestion. Do not use FAQ markup merely to chase rich results. Use real performance and accessibility checks; static heuristics cannot prove compliance. Track AI referrals as available; no attribution claims without data.
