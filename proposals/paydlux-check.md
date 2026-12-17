# Paydlux Check

## Basic details
- Project name: Paydlux Check (part of Paydlux)
- What does it do? (2–3 sentences): Metered preflight for HTTP 402 endpoints: before an agent pays a seller for the first time it POSTs the seller's URL to check.paydlux.com, which parses that endpoint's own payment terms (payTo, asset, network, amount), flags them if they cannot be read instead of vouching, and returns a PAYABLE / NOT_PAYABLE / REFUSED verdict as a report anchored by a ledger-verified proof. A free quick verdict is available at POST /free; full reports cost 0.08 XLM, paid through the same 402 door. Part of the open-source Paydlux payment infrastructure for AI agents (MIT).
- Type: API
- Official website: https://paydlux.com/check/ (service host: https://check.paydlux.com)
- Logo URL: https://paydlux.com/favicon.svg
- Documentation or getting-started link: https://paydlux.com/openapi.json and https://paydlux.com/llms.txt
- Public support channel: https://github.com/Mesher589/paydlux/issues

## Networks and activity
- Networks: other — Stellar mainnet (public payments settle in native XLM)
- Public explorer or analytics link, if available: settlement is visible on Stellar mainnet; each full report carries a ledger-verified proof the reviewer can re-check on any Stellar explorer. No aggregate public feed yet.
- App contract/program or receiving addresses, with their networks, if available: the receiving address is published in every 402 challenge the service returns (GET https://paydlux.com/api/check with no query shows the terms and price); not duplicated here.
- Proof that you represent the project (official website, repository or public announcement): official repository https://github.com/Mesher589/paydlux (same GitHub account as the io.github.Mesher589/paydlux entry in the official MCP Registry, registry.modelcontextprotocol.io; domain paydlux.com).

## Payments — only if your product accepts payments
- Paid endpoint and HTTP method: POST https://check.paydlux.com/check (unpaid request → 402 with terms). Free quick verdict: POST https://check.paydlux.com/free. Terms are also returned by GET https://paydlux.com/api/check (no query).
- Facilitator used: first-party — Paydlux runs this 402 door and settlement itself; the gateway code is in the MIT repository (sdk/gateway.ts and the server code under src/).
- Payment scheme/version: x402-style HTTP 402 challenge; scheme "stellar-exact", asset "stellar:public" as advertised in https://paydlux.com/openapi.json.
- Token contract/mint and decimals, with network: native XLM on Stellar mainnet (no contract/mint — the native asset); 7 decimals.
- Successful payment transaction link for each supported network: not included in this proposal (0.08 XLM ≈ one or two US cents); a reviewer can obtain a live settlement plus its report by paying the 402 once, or get a free quick verdict via POST /free.
- Facilitator applicants: Not applicable.

## Website application
- Website application reference, if you have one: none
- Related issue or previous pull request, if any: none

No private contact details, passwords, API keys, private keys or signed payment authorizations are included.
