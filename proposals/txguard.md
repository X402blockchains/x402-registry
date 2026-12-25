# TxGuard

## Basic details
- Project name: TxGuard
- What does it do? (2–3 sentences): Pre-sign security service for AI agents that sign crypto transactions. It simulates unsigned EVM (10 chains) and Solana transactions, runs token honeypot buy/sell-back tests, and checks addresses, EIP-712 signatures and x402 payment authorizations, returning ALLOW / WARN / BLOCK. Free checks are available over HTTP, remote MCP (15 tools) and A2A; 8 forensic report endpoints are paid per call via x402 (USDC on Base) and charged only after the report is produced. Automated screening, not an independent audit or certification.
- Type: API, remote MCP server and A2A agent
- Official website: https://txguard.aiutino-sfida.workers.dev
- Logo URL: https://txguard.aiutino-sfida.workers.dev/logo.png
- Documentation or getting-started link: https://txguard.aiutino-sfida.workers.dev/docs (x402 guide: https://txguard.aiutino-sfida.workers.dev/x402, OpenAPI: https://txguard.aiutino-sfida.workers.dev/openapi.json, x402 manifest: https://txguard.aiutino-sfida.workers.dev/.well-known/x402.json, MCP: https://txguard.aiutino-sfida.workers.dev/mcp, A2A Agent Card: https://txguard.aiutino-sfida.workers.dev/.well-known/agent-card.json)
- Public support channel: GitHub issues at https://github.com/idioma/txguard/issues; contact email published in the OpenAPI document: 9yzaksc2@mail.grokbot.com

## Networks and activity
- Networks: Base (eip155:8453) for payments; checks cover 10 EVM chains and Solana
- Public explorer or analytics link, if available: https://www.x402scan.com/server/398b5332-38cd-4f05-ba20-63a2c55083ac (8 paid endpoints registered); live counters at https://txguard.aiutino-sfida.workers.dev/stats
- App contract/program or receiving addresses, with their networks, if available: payTo 0xf6C8EdA067CAd4784F1DfB0bf17498795D6C3D60 on Base (as returned in the 402 challenge)
- Proof that you represent the project (official website, repository or public announcement): https://github.com/idioma/txguard (MIT, linked from the website); this pull request is opened from the same GitHub account that owns the repository.

## Payments — only if your product accepts payments
- Paid endpoint and HTTP method: POST /v1/preflight ($0.01), POST /v1/token-verdict ($0.01), POST /v1/batch-token-verdict ($0.03), POST /v1/address-report ($0.01), POST /v1/typed-data-report ($0.01), POST /v1/guard-report ($0.01), POST /v1/batch-guard-report ($0.03), POST /v1/x402-report ($0.01). An unpaid request returns HTTP 402 with an x402 v2 PAYMENT-REQUIRED header. Free checks (for example POST /v1/verdict, POST /v1/token-check) are not charged.
- Facilitator used: PayAI (https://facilitator.payai.network)
- Payment scheme/version: x402 v2, exact (v1 clients also supported)
- Token contract/mint and decimals: USDC 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913 on Base, 6 decimals
- Successful payment transaction link for each supported network: not included in this proposal. The service has settled paid calls (see /stats, which counts settled x402 payments including operator tests); a reviewer can obtain a live settlement by paying one $0.01 endpoint, or use the free checks without payment.
- Facilitator applicants: Not applicable

## Website application
- Website application reference, if you have one: none
- Related issue or previous pull request, if any: https://github.com/X402blockchains/awesome-x402/pull/101 (separate awesome-list entry, open)

Affiliation: submitted by the TxGuard project account (idioma).
