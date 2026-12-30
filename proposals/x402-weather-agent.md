# x402 Weather Agent

## Requested scope
- Basic website profile (resource inclusion). Payment/activity verification is not requested for the listing as a whole. The one existing route-specific settlement we have is listed below, labeled as an operator test; every other route and Base are submitted as resource-only, with no settlement or customer-volume claim.

## Basic details
- Project name: x402 Weather Agent
- Description: Weather and Polymarket temperature-market data for AI agents: free settlement checker and any-city forecasts, paid briefings over x402 (USDC on Base/Celo). Open-source MIT service and remote MCP server.
- Type: APIs & data
- Official website: https://x402-weather-agent.onrender.com
- Logo URL: https://raw.githubusercontent.com/pedieth/x402-weather-agent/main/assets/logo.png
- Documentation: https://github.com/pedieth/x402-weather-agent#readme (getting started), https://x402-weather-agent.onrender.com/llms.txt, https://x402-weather-agent.onrender.com/openapi.json
- Public repository: https://github.com/pedieth/x402-weather-agent
- Public support: https://github.com/pedieth/x402-weather-agent/issues
- Official X account: None

## Networks and ownership
- Networks: Base (eip155:8453), Celo (eip155:42220). Both mainnet.
- Proof of project ownership: service and repository published under the same GitHub account submitting this proposal (pedieth); MCP Registry listing also published from https://github.com/pedieth/x402-weather-agent

## Payments
- x402 manifest: https://x402-weather-agent.onrender.com/.well-known/x402
- Scheme/version: x402 v2, exact (EIP-3009 transferWithAuthorization)
- Paid routes: GET /briefing?city=NYC $0.01, GET /market-brief?city=NYC $0.03, GET /signal/weather-markets $0.05, GET /signal/{marketId} $0.02
- Assets: USDC on Base 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913 (6 decimals); USDC on Celo 0xcebA9300f2b948710d2653dD7B07f33A8B32118C (6 decimals); USDT on Celo 0x48065fbBE25f71C9282ddf5e1cD6D6A887483D5e (6 decimals)
- Recipient (pay-to, Base and Celo): 0x604052C4C5E1b179B24F470aC9eBdFcC2E8ADc51
- Facilitators (as configured in the code, routed by network):
  - Celo (eip155:42220): Celo x402 facilitator, https://api.x402.celo.org ([src/config.ts](https://github.com/pedieth/x402-weather-agent/blob/main/src/config.ts), `FACILITATOR_URL`)
  - Base (eip155:8453): Coinbase CDP x402 facilitator, https://api.cdp.coinbase.com/platform/v2/x402 ([src/config.ts](https://github.com/pedieth/x402-weather-agent/blob/main/src/config.ts), `BASE_FACILITATOR_URL`; routing in [src/facilitator.ts](https://github.com/pedieth/x402-weather-agent/blob/main/src/facilitator.ts))
- Not x402: the /minipay page takes plain onchain token transfers checked by the service, with no facilitator. They are not part of this x402 listing.

## Existing payment evidence (OPERATOR TEST, not customer activity)
- Route: GET /briefing?city=NYC
- Network/asset/amount: Celo mainnet (eip155:42220), USDT, 0.01 (10000 atomic, 6 decimals), 2026-11-28 13:35 UTC
- Transaction: https://celoscan.io/tx/0x9a62bc14293a10b8cd84cfd5623feca76534ebc073031f9f944b12223336aa51 (block 83972164, status success; USDT Transfer 0x576099d1…1ee0 → 0x6040…dc51, 0.01 USDT)
- Payer 0x576099d18f380677e341c1915bcd7d7791e11ee0 was the operator's own throwaway test wallet, funded with 0.02 USDT from the agent's wallet. Recorded in commit https://github.com/pedieth/x402-weather-agent/commit/027c558907d74b286af54db66b32cb0085bfd92b. The raw response was not retained.
- No route-specific settlement evidence is claimed for /market-brief, /signal/weather-markets, /signal/{marketId}, or for Base: those are submitted resource-only.

## Growth interests (planned services)
Not selected

No private credentials or signed payment authorizations.
