# Agent interfaces: MCP and WebMCP

MCP exposes structured domain operations to compatible clients over a supported transport. WebMCP exposes browser-context tools to compatible browser agents; these are separate integrations and neither implies discovery by ChatGPT. Select only where user value justifies maintenance.

## Design

- List meaningful user intents; map each to existing authenticated API/domain service. Avoid generic arbitrary SQL, shell, HTTP fetch, file access or admin tools. Use small scoped tools with explicit constraints and descriptions.
- Suggested read-only tools: `search_products`, `get_product_details`, `check_availability`, `estimate_shipping`, `list_services`, `get_public_pricing`, `search_docs`. Use actual availability, currency, timestamps and stable identifiers; never leak internal fields.
- For supported writes: `create_cart`, `update_cart`, `prepare_checkout`, `request_appointment`. Distinguish a draft from a real booking/order. Show exact scope and price, expiry, currency, recipient and consequences for user confirmation before irreversible action. Use short-lived opaque handles tied to the user/tenant, idempotency, server-side permission and amount checks. Avoid payment data entirely.
- Tool contracts: name, description, typed JSON input with bounds, predictable structured output, error codes, provenance/freshness, side effects, required scopes, confirmation and idempotency semantics. See `../templates/tool-contract.json`. Tool annotations are hints, not security controls. Never trust caller-supplied tenant/user IDs for authorization.

## MCP server

Verify the current specification, SDK version, target client's supported protocol, transport and auth requirements before choosing implementation. Reuse domain services; use official SDK and HTTPS for remote service; local stdio only for trusted developer workflow. Validate origin when applicable, authorization tokens (issuer, audience, expiry, scopes), resource ownership, rate limits and logging; prevent token passthrough, SSRF, cross-tenant access and prompt injection. Do not implement a homegrown protocol if an appropriate maintained SDK exists. Test discovery, schemas, valid/invalid inputs, authentication failure, forbidden cross-tenant request, timeouts, concurrency, stale state and retry idempotency. Use an MCP inspector or SDK integration tests where available. Do not expose server or publish a plugin without approval. A public plugin submission requires separate provider review.

## WebMCP browser integration

Consult current Chrome/W3C guidance and framework docs. As of 2026-11-27 current Chrome guidance uses `document.modelContext`, not the obsolete `navigator.modelContext`. Use HTTPS, feature detection and the supported framework registration/cleanup lifecycle. Read actual docs for tool registration and cancellation rather than assuming API signatures. Keep human controls and existing forms operational even if API is absent. Use declarative form integration when supported and suitable, or imperative tools for structured domain tasks; do not use browser APIs as a security boundary. Restrict origins and sensitive tool exposure; register only in relevant page/auth context, remove tools on unmount/logout, prevent duplicates, validate server-side. Avoid global registration on all routes. Test supported browser, unsupported browser fallback, page transitions, invalid input, logged-out and cross-user state, and cancellation. Do not claim ChatGPT uses WebMCP for a particular site absent official or observed evidence.

## Example contract, not implementation

`get_product_details({product_id, variant_id?})` returns public title, variant, price (integer minor units + currency), availability, URL and updated timestamp; or a structured not-found error. A real backend resolves the ID. Never return placeholder stock or hardcode invented pricing. `prepare_checkout` returns a reviewable quote and checkout URL; does not charge a card. Only an approved payment flow completes an order.
