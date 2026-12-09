# agentshield.live

## Basic details
- Project name: agentshield.live
- What does it do? (2–3 sentences): Pay-per-call checks an AI agent runs before money moves. `/payee` checks a supplier against the official company register, EU VIES, GLEIF, IBAN format and a name match in one answer; `/transfer`, `/invoice`, `/register` and `/gleif` cover transfers, invoice arithmetic and register lookups, plus cheaper single checks. `/payee/batch` vets up to 10 suppliers in one call, and `/watch` rechecks one supplier for 30 days. Not a sanctions screen.
- Type: API
- Official website: https://agentshield.live
- Logo URL: https://agentshield.live/agentshield-logo-256.png
- Documentation or getting-started link: https://agentshield.live/openapi.json (OpenAPI), https://agentshield.live/.well-known/x402.json (x402 manifest), https://agentshield.live/mcp (remote MCP, official MCP registry name live.agentshield/facts)
- Public support channel: support@agentshield.live (public support address listed on the website)

## Networks and activity
- Networks: Base (eip155:8453)
- Public explorer or analytics link, if available: https://www.x402scan.com (search agentshield.live)
- App contract/program or receiving addresses, with their networks, if available: payTo 0xC87e9a5F237eADA767E57eee8fae67aB565225AE on Base (as returned in the 402 challenge)
- Proof that you represent the project (official website, repository or public announcement): https://github.com/bartelmost/agentshield-agent-kit (linked from https://agentshield.live); this PR is opened from the same GitHub account.

## Payments — only if your product accepts payments
- Paid endpoint and HTTP method: GET https://agentshield.live/payee (0.05 USDC), GET/POST https://agentshield.live/transfer (0.02), GET/POST https://agentshield.live/invoice (0.03), GET https://agentshield.live/register (0.02), GET https://agentshield.live/gleif (0.02), POST https://agentshield.live/payee/batch (0.35), POST https://agentshield.live/watch (0.20). Probe: `curl -i 'https://agentshield.live/gleif?code=529900T8BM49AURSDO55'` returns 402. An empty POST body on `/payee/batch` or `/watch` is 404 and is not charged.
- Facilitator used: Coinbase CDP. The production server uses `createX402Server` from `@coinbase/cdp-sdk/x402`. The live 402 extension `builder-code` is `cdp_sdk_server`. The service is indexed in Coinbase Bazaar.
- Payment scheme/version: x402 v2, exact
- Token contract/mint and decimals: USDC 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913 on Base, 6 decimals
- Successful payment transaction link for each supported network: https://basescan.org/tx/0xf9cb9f5230c182b16ad7943f886df9ed7bbaf8212b5117a04e3b741602da7ba2
- Facilitator applicants: Not applicable

## Website application
- Website application reference, if you have one: none
- Related issue or previous pull request, if any: none

Affiliation: I operate agentshield.live (Johannes Hofmann, Bamberg, Germany).
