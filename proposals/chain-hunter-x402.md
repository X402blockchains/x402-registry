# x402 Audit API Seller

## Basic details
- Project name: x402-audit-api (this application was originally filed as "chain-hunter-x402"; the retired development host has been replaced by the production host below)
- Consolidation, not a duplicate: this proposal consolidates and updates the existing x402-audit-api record already approved and merged in X402blockchains/awesome-x402#53 (entry "x402-audit-api", merged 13 December 2026) into the canonical registry. It is the same single project operated by IVANLI2412, so no second resource entry is claimed and no duplicate website entry is created; awesome-x402#19 is reconciled with #53 and this registry proposal instead of adding another listing.
- What does it do? (2–3 sentences): Deterministic static security audits for AI agents, paid per call with USDC on Base through HTTP 402. Ten routes cover JSON/ABI/repository quick audits, market pulse, EVM address risk, Solana SPL token audit, deep security scan, full repository audit, protocol due diligence, a prepaid audit bundle, pre-launch certification and an enterprise audit suite. All ten routes settle in USDC on Base mainnet via the x402 v2 exact scheme; the same ten tools are also published over MCP.
- Type: paid API; not a facilitator.
- Official website: https://x402-audit-api.mud-decimal-451.workers.dev/
- Logo URL: https://raw.githubusercontent.com/IVANLI2412/x402-registry/chain-hunter-proposal/logos/x402-audit-api.svg — the first-party x402-audit-api project logo (dark shield with teal/blue check and "x402 AUDIT API" wordmark), i.e. the same project logo SVG supplied publicly and approved in X402blockchains/awesome-x402#53, committed with this proposal at `logos/x402-audit-api.svg` (canonical in-repo path once merged). Verified HTTP 200 with `Content-Type: image/svg+xml` on 15 December 2026. The third-party Solidity/GitHub technology icons previously used from a public icon CDN are no longer used, because they are generic technology icons rather than this project's brand. The production host still serves no image route: `/logo.svg` returns the plain-text landing page with `Content-Type: text/plain`, so no host logo URL is claimed.
- Documentation or getting-started link: https://x402-audit-api.mud-decimal-451.workers.dev/skill.md (agent quickstart, pricing and payment flow), https://x402-audit-api.mud-decimal-451.workers.dev/.well-known/x402.json (machine-readable manifest), https://x402-audit-api.mud-decimal-451.workers.dev/llms.txt (agent index) — all HTTP 200
- Public support channel: https://github.com/IVANLI2412/x402-audit-api/issues (HTTP 200)
- Official X (Twitter) account: none — no official account exists

## Networks and activity
- Networks: Base mainnet (eip155:8453) for all 10 endpoints. Solana is used only as a data source by `/api/solana-token-audit`; that route is also paid in USDC on Base. There is no Solana settlement and no other settlement network.
- Public explorer or analytics link, if available: none published yet; the service is newly listed
- App contract/program or receiving addresses, with their networks, if available:
  - Base (eip155:8453) payee: 0x86AC907eaB1a45A7c1d8c5Fe5264e72C017378fE
- Proof that you represent the project: This proposal is submitted by the repository owner IVANLI2412 (https://github.com/IVANLI2412/x402-audit-api); the live manifest at https://x402-audit-api.mud-decimal-451.workers.dev/.well-known/x402.json publishes the same payTo address, asset and network.

## Payments — only if your product accepts payments
- Paid endpoint and HTTP method (all routes are POST unless noted; prices and raw amounts are taken from the live manifest and /skill.md):
  - POST /api/query — $0.01 (10000 atomic)
  - POST /api/market-pulse — $0.01 (10000 atomic)
  - POST /api/address-risk — $0.02 (20000 atomic)
  - POST /api/solana-token-audit — $0.05 (50000 atomic)
  - POST /api/security-scan — $0.10 (100000 atomic)
  - POST /api/full-repo-audit — $5.00 (5000000 atomic)
  - POST /api/protocol-due-diligence — $15.00 (15000000 atomic)
  - POST /api/guard-bundle-500 — $25.00 (25000000 atomic)
  - POST /api/pre-launch-certification — $50.00 (50000000 atomic)
  - POST /api/enterprise-audit-suite — $150.00 (150000000 atomic)
- Free discovery routes (no payment): GET /, GET /.well-known/x402.json, GET /skill.md, GET /llms.txt
- Facilitator used: not named in the public documentation. Settlement verification is delegated to an x402 facilitator, and no facilitator URL is published in the manifest, README or skill document.
- Payment scheme/version: x402 v2, scheme "exact" (EIP-3009 TransferWithAuthorization); every manifest entry carries `"x402Version": 2`
- Token contract/mint and decimals: USDC on Base, 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913, 6 decimals
- Successful payment transaction link for each supported network: none available — see the note below
- Facilitator applicants: Not applicable

## Payment examples and transaction references
No full transaction hashes are supplied in this follow-up. The four operator examples previously listed here referenced the retired Codespaces development host and carried no verifiable transaction reference, so they are withdrawn rather than repeated. Publishing a transaction hash that cannot be independently verified would not satisfy item 2 of the review request, and no repeat payment was requested. Per the reviewer's note, existing valid payment evidence remains on record.

Request shapes and prices are reproducible without payment: each route's `inputSchema` and `example` are returned in the HTTP 402 challenge and are also published in the manifest.

## Verified unpaid discovery
`POST https://x402-audit-api.mud-decimal-451.workers.dev/api/query` without a payment header returns HTTP 402 with the header `X-Payment-Required: true` and a JSON body carrying `"x402Version": 2`, the resource description, its `inputSchema`/`example`, and an `accepts` array whose scheme is `exact`. Verified 14 December 2026.

| Network | Token | Atomic amount for checked endpoint | Payment recipient |
|---|---|---|---|
| Base mainnet — eip155:8453 | USDC — 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913 | 10000 (0.01 USDC at 6 decimals) for POST /api/query | 0x86AC907eaB1a45A7c1d8c5Fe5264e72C017378fE |

All ten routes advertise the same network, asset and recipient; only the amount changes.

## Buyer guide
- Exact x402 v2 flow (402 challenge → payment in USDC on Base → retry with the `X-Payment` header → paid result), plus referral terms and security notes: https://x402-audit-api.mud-decimal-451.workers.dev/skill.md, sections "x402 flow" and "Security notes". The same flow is described for MCP clients in https://github.com/IVANLI2412/x402-audit-api#how-it-works
- Availability: the production host is a permanent public deployment, not a temporary development URL. Every host link above returned HTTP 200 (or HTTP 402 for the paid routes) when checked on 14 December 2026, and the first-party logo asset URL was verified HTTP 200 on 15 December 2026.

## Ownership reference
- Repository: https://github.com/IVANLI2412/x402-audit-api (owner IVANLI2412, HTTP 200)
- Live manifest: https://x402-audit-api.mud-decimal-451.workers.dev/.well-known/x402.json (returns HTTP 200 with 10 resources)
- Official MCP Registry id: io.github.IVANLI2412/x402-audit-api
- SHA of latest commit: 59f1f27 (https://github.com/IVANLI2412/x402-audit-api/commit/59f1f272605c831e74e365abfa4ec701b12ab07b)

## Status
- Status: production host and documentation checked over HTTP on 14 December 2026; generic third-party icons replaced with the project's own first-party logo (`logos/x402-audit-api.svg`, HTTP 200) on 15 December 2026. This proposal consolidates and updates the already-approved X402blockchains/awesome-x402#53 record in the canonical registry; it is not a second listing. Payment evidence unchanged from the record already on file. This is a reviewed proposal, not a deployment or facilitator approval.
- Application: (this PR)
- Review date: 15 December 2026 (America/Santiago)
