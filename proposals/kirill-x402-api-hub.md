# Kirill x402 API Hub

## Basic details
- Project name: Kirill x402 API Hub
- What does it do? (2-3 sentences): Deterministic web reading, B2B revenue intelligence, HTTP security headers, RFC 7208 SPF/DMARC audits, prompt-injection scanning, Ed25519 oracle attestations, stateful KV memory/watchers, and curated feeds for AI agents. Exposes 50 paid x402 v2 endpoints ($0.01-$0.10 USDC on Base) with no API keys or accounts required.
- Type: API (plus Streamable HTTP MCP server & Google A2A-x402 contractor)
- Official website: https://kirill-x402-api-hub.srbrkirill.workers.dev
- Logo URL: https://avatars.githubusercontent.com/u/362978852?v=4
- Documentation or getting-started link: https://kirill-x402-api-hub.srbrkirill.workers.dev/llms.txt (OpenAPI: https://kirill-x402-api-hub.srbrkirill.workers.dev/openapi.json; x402 manifest: https://kirill-x402-api-hub.srbrkirill.workers.dev/.well-known/x402.json; MCP: https://kirill-x402-api-hub.srbrkirill.workers.dev/mcp; A2A card: https://kirill-x402-api-hub.srbrkirill.workers.dev/.well-known/agent-card.json)
- Public support channel: https://github.com/srbrkirill-arch/sitepulse-x402-mcp/issues
- Official X profile: None (no official project/operator X account exists).

## Networks and activity
- Networks: Base (eip155:8453)
- Public explorer or analytics link, if available: https://basescan.org/address/0x491fa9497e33e8513430755626b31ecb4802987e
- App contract/program or receiving addresses, with their networks, if available: Base (eip155:8453) payee 0x491fa9497e33e8513430755626b31ecb4802987e
- Proof that you represent the project: See "Ownership reference" below.

## Payments - only if your product accepts payments
- Paid endpoint and HTTP method: 50 paid endpoints ($0.01-$0.10 USDC), including `GET https://kirill-x402-api-hub.srbrkirill.workers.dev/v1/read/markdown` ($0.01 USDC / 10000 atomic), `GET https://kirill-x402-api-hub.srbrkirill.workers.dev/v1/audit/security` ($0.02 USDC / 20000 atomic), `GET https://kirill-x402-api-hub.srbrkirill.workers.dev/v1/niche/prompt-injection-scan` ($0.08 USDC / 80000 atomic), and `GET https://kirill-x402-api-hub.srbrkirill.workers.dev/v1/feeds/audit-dataset` ($0.10 USDC / 100000 atomic). Free discovery routes: `/`, `/health`, `/catalog`, `/llms.txt`, `/openapi.json`, `/.well-known/x402.json`, `/.well-known/agent-card.json`, `/mcp`.
- Facilitator used: PayAI Network (https://facilitator.payai.network)
- Payment scheme/version: x402 v2, exact (USDC TransferWithAuthorization; extra name "USD Coin", version "2")
- Token contract/mint and decimals: USDC on Base, 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913, 6 decimals
- Successful payment transaction link for each supported network:
  - Base mainnet ($0.08 USDC, block 65933713): https://basescan.org/tx/0x542e8a90e92cda372d9b65cbfab45772b398947bd0e7ec99137e2e835b28f86a
  - Base mainnet ($0.01 USDC, block 64865861): https://basescan.org/tx/0xfc8e0c7461d084ff5e14e67357b91fe96259cb957d26de16cf5331481bc2ca08
- Facilitator applicants: Not applicable

## Website application
- Website application reference, if you have one: none
- Related issue or previous pull request, if any: none

## Ownership reference
- https://github.com/srbrkirill-arch/sitepulse-x402-mcp is published under the same GitHub account (`srbrkirill-arch`) that opened this pull request and links the Glama MCP connector for `kirill-x402-api-hub`.
