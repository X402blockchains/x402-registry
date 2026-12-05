# Lordevo Shop

## Basic details
- Project name: Lordevo Shop
- What does it do? Lordevo Shop is a hosted pay-per-call API and remote MCP server for AI agents. It provides 64 MCP tools (58 quick checks, site_report, and 5 free helpers) for website, DNS, SEO and data checks. Payment is per call in USDC on Base via x402; there is no account and no API key.
- Type: API
- Official website: https://shop.lordevo.com
- Logo URL: https://shop.lordevo.com/icon-192.png
- Documentation or getting-started link: https://shop.lordevo.com/llms.txt (getting started: https://shop.lordevo.com/start)
- Public support channel: hello@lordevo.com (the contact published in https://shop.lordevo.com/llms.txt)

## Networks and activity
- Networks: Base
- Public explorer or analytics link, if available: https://x402-list.com/services/lordevo-shop
- App contract/program or receiving addresses, with their networks, if available: Base (eip155:8453) payTo 0x0876A79Bb5A88Bf338E6b47b4530359527b01d73 (from a live unpaid HTTP 402 on GET https://shop.lordevo.com/api/quick/can-fetch?url=https://example.com, checked 1 Dec 2026)
- Proof that you represent the project (official website, repository or public announcement): official site https://shop.lordevo.com; docs at https://shop.lordevo.com/llms.txt (operated by Lordevo); public repo https://github.com/forbot26/lordevo-shop-mcp

## Payments — only if your product accepts payments
- Paid endpoint and HTTP method: GET https://shop.lordevo.com/api/quick/can-fetch?url= (and the other listed quick-check and flagship endpoints). Remote MCP is https://shop.lordevo.com/mcp (streamable HTTP). Current list prices, checked against the live unpaid 402 and the public docs on 1 Dec 2026: quick checks from 0.0021 USDC per call (2100 atomic; 51 of 58 quick checks); page-quality 0.0022 USDC; six quick checks at 0.005 USDC; site report 0.005 USDC; SEO audit 1 USDC; safe scan 0.50 USDC; deep scan 2.50 USDC. Free trial: 3 calls per IP per UTC day on tools priced up to 0.0022 USDC. Five helpers are free.
- Facilitator used: Coinbase CDP, as stated on https://shop.lordevo.com/llms.txt. x402-list.com also reports settlements via Coinbase.
- Payment scheme/version: x402 v2 exact (a v1 body is also sent). Live 402 for can-fetch: scheme exact, network eip155:8453, amount 2100, asset 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913 (USDC on Base, 6 decimals), payTo 0x0876A79Bb5A88Bf338E6b47b4530359527b01d73.
- Token contract/mint and decimals: USDC on Base, 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913, 6 decimals
- Successful payment transaction link for each supported network: on-chain USDC transfer to the payTo above on Base: https://basescan.org/tx/0x1c0e41a8291420efc0b3f94c24234a8386444123bf475cb6c6c49fc1fc8850e1 (block 61108873, 23 Nov 2026 05:35:50 UTC, status success; 3000 atomic USDC from 0x82cef1cdc34d65cf690235dc24e823a6585a6f86). The 3000-atomic amount is the historical transfer on that transaction, not the current list price (quick checks are now from 2100 atomic / 0.0021 USDC). Transaction listed on 402radar.io/shop.lordevo.com and confirmed with a Base RPC receipt.
- Facilitator applicants: Not applicable

Measured settlement counts from x402-list.com, checked 1 Dec 2026 (source: https://x402-list.com/api/v1/services/lordevo-shop and https://x402-list.com/services/lordevo-shop; "Data: x402-list.com (CC BY 4.0)"; the source describes these as a conservative undercount of USDC settlements via facilitators it measures, on eip155:8453): 1,089 settlements in the prior 30 days; 1,202 all-time in its harvest window; last settlement 26 Nov 2026 10:31:17 UTC; first settlement seen 26 Oct 2026 07:56:11 UTC. Individual transaction hashes are not published in that API.

## Website application
- Website application reference, if you have one: none
- Related issue or previous pull request, if any: none
