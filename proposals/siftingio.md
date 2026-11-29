# SiftingIO

## Basic details
- Project name: SiftingIO (x402 market data)
- What does it do? (2–3 sentences): Real-time and historical market data that AI agents buy per call in USDC on Base with x402, with no account and no API key. It covers live prices and quotes for forex, crypto, US stocks and commodities/metals, historical OHLCV bars, market movers, buy/neutral/sell technical signals, SEC fundamentals (financials, ratios, filings, insiders, 13F), market hours and the US economic calendar. Failed requests (4xx/5xx) are never settled.
- Type: API
- Official website: https://sifting.io/x402
- Logo URL: https://x402.sifting.io/icon.png
- Documentation or getting-started link: https://x402.sifting.io/llms.txt (OpenAPI: https://x402.sifting.io/openapi.json; discovery: https://x402.sifting.io/.well-known/x402; free response samples: https://x402.sifting.io/samples/getLastTrade)
- Public support channel: info@sifting.io (published on https://x402.sifting.io/openapi.json)

## Networks and activity
- Networks: Base
- Public explorer or analytics link, if available: https://basescan.org/address/0xDFf9d1671B5B0E91148caf4CDd67a091AF42AAAa (receiving address); x402scan: https://www.x402scan.com
- App contract/program or receiving addresses, with their networks, if available: Base (eip155:8453) payee 0xDFf9d1671B5B0E91148caf4CDd67a091AF42AAAa
- Proof that you represent the project: see "Ownership reference" below.

## Payments — only if your product accepts payments
- Paid endpoint and HTTP method: GET https://x402.sifting.io/v1/last/trade/{venue}/{symbol} (e.g. /v1/last/trade/forex/EURUSD, $0.002). 39 GET routes in total, $0.002–$0.02 per call, listed in https://x402.sifting.io/.well-known/x402. Free: /openapi.json, /llms.txt, /.well-known/x402, /samples/{operationId}.
- Facilitator used: Coinbase CDP (https://api.cdp.coinbase.com/platform/v2/x402)
- Payment scheme/version: x402 v2, exact (USDC transferWithAuthorization; extra name "USD Coin", version "2")
- Token contract/mint and decimals: USDC on Base, 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913, 6 decimals
- Successful payment transaction link for each supported network: see "Payment example" below.
- Facilitator applicants: Not applicable

## Website application
- Website application reference, if you have one: none
- Related issue or previous pull request, if any: none

## Payment example (Base mainnet, paid by an outside wallet)
- Request: GET https://x402.sifting.io/v1/fnd/markets/{market}/status (market open/closed status), 200 OK
- Amount: 0.002 USDC (2000 atomic, 6 decimals) on Base mainnet (eip155:8453), 2026-11-28 14:17 UTC
- Payer: 0xA1d1C0cf717402ff3651aA4873CcF96410B01978 — not a wallet of the operator
- Transaction: https://basescan.org/tx/0x25630195bc1ae971e8b7b2187d501dd0326009b0c8ef5c3b6bb7906b1fea0ef8 (USDC Transfer 0xA1d1…1978 → 0xDFf9…AAAa; submitted by the facilitator relayer 0x8cda367232d78c067116e3260da881d2da8ffa39)

## Operator test — OPERATOR TEST, not customer activity
- 2026-11-28: https://basescan.org/tx/0x61ae9b52951d6e598cf303a60a8662747e9dd1bacfb700d8295c982cab0b2ba3 (GET /v1/last/trade/forex/EURUSD, 0.002 USDC). Payer 0x35e0dD48190c02f6511681Eb0013c2A8570cE44e is the operator's own test wallet; it seeds each route once so it appears in the CDP Bazaar.

## Ownership reference
- https://sifting.io/x402 (the official SiftingIO website) documents the x402 gateway at https://x402.sifting.io; browsers visiting https://x402.sifting.io are redirected there.
- https://x402.sifting.io/.well-known/x402 carries `ownershipProofs`: an EIP-191 signature of the origin `https://x402.sifting.io` by the payee wallet 0xDFf9…AAAa (verified by x402scan).
- Operator: SaltingIO LLC (Wyoming). Affiliation: I am the founder; this proposal is for our own product.

## Buyer guide
- How to call and pay, prices, parameters and examples: https://x402.sifting.io/llms.txt and https://x402.sifting.io/openapi.json. Every route returns HTTP 402 with x402 v2 terms (PAYMENT-REQUIRED); retry with PAYMENT-SIGNATURE. A failed request is not charged.
