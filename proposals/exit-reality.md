# exit-reality

## Basic details
- Project name: exit-reality
- What does it do? (2–3 sentences): Exit Reality prices the sell side of a Solana token. It quotes the buy, then the sell of the exact tokens a buy would return, at the size named, and reads the mint account for Token-2022 exit risks (transfer fee, transfer hook, permanent delegate, pausable). It returns a verdict (`clean`, `costly`, `sell_taxed`, `sell_risk`, `no_exit`, `no_entry`), the round-trip cost, the buy and sell legs, the mint policy and a size sweep, as an HTTP API and a hosted MCP server.
- Type: API (with a hosted MCP server at `/mcp`)
- Official website: https://exitreality.archlinuxonthinkpad.workers.dev/ (hosted on Cloudflare Workers, workers.dev subdomain)
- Logo URL: https://raw.githubusercontent.com/5xbb/exitreality-mcp/master/logo.svg
- Documentation or getting-started link: https://exitreality.archlinuxonthinkpad.workers.dev/llms.txt (OpenAPI: https://exitreality.archlinuxonthinkpad.workers.dev/openapi.json; discovery: https://exitreality.archlinuxonthinkpad.workers.dev/.well-known/x402)
- Public support channel: https://github.com/5xbb/exitreality-mcp/issues

## Networks and activity
- Networks: Solana mainnet (`solana:5eykt4UsFv8P8NJdTREpY1vzqKqZKvdp`)
- Public explorer or analytics link, if available: none registered yet (not indexed by x402scan); an operator test settlement exists (below); no customer payments yet
- App contract/program or receiving addresses, with their networks, if available: Solana (`solana:5eykt4UsFv8P8NJdTREpY1vzqKqZKvdp`) payee `8Bwmr8Tyn3vu69Exdv4GzRad4ubKybsGbkXnHqtTG1Bj` (USDC associated token account `BapTBiZiYMnLf2DcHhZutM6ZidoZAGQdku7zF77fAPz7`)
- Proof that you represent the project: see "Ownership reference" below.

## Payments — only if your product accepts payments
- Paid endpoint and HTTP method: GET /v1/exit ($0.005), GET /v1/exit/batch ($0.005), GET /v1/policy ($0.005), GET /v1/radar ($0.005), GET /v1/launch ($0.005), GET /v1/launch/board ($0.01). Free: GET /trial (10 calls), GET /scan, GET /report, GET /launch, GET /radar, GET /payments, and the hosted MCP endpoint /mcp (free tools `exit_radar`, `wallet_scan`, `free_trial`; 10-call trial, then the same x402 prices).
- Facilitator used: PayAI (https://facilitator.payai.network)
- Payment scheme/version: x402 v2, exact
- Token contract/mint and decimals: USDC on Solana, `EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v`, 6 decimals
- Successful payment transaction link for each supported network: see "Payment example" below (operator test).
- Facilitator applicants: Not applicable


## Payment example (operator test, owner-funded)
This was an operator test paid from the service's own buyer wallet into its receiving wallet; both wallets are controlled by the operator, so it is not a customer sale.
- Request: GET https://exitreality.archlinuxonthinkpad.workers.dev/v1/launch?mint=5HAc7Kc1gxwBwHzaGfLx6Z1k43uy2mGJRWRtckT5pump&sizes=0.01 (one call, no retry)
- Amount: 0.005 USDC (5000 atomic, 6 decimals) on Solana mainnet (`solana:5eykt4UsFv8P8NJdTREpY1vzqKqZKvdp`)
- Facilitator: PayAI (https://facilitator.payai.network)
- Transaction: https://explorer.solana.com/tx/65eX3fePGqtUXVWpYP98RC8nTaQr7mu2pvRc4TjR7Wyeqb7REHCuh6VzfRhd6rdXmRfFtdqjFQUFZ6GGTifZBwJ5 (slot 481940433, status success; USDC balance change 0.005 → 0 for payer and +0.005 for payee)
- HTTP status: 200
- Decoded PAYMENT-RESPONSE: `{"success": true, "transaction": "65eX3fePGqtUXVWpYP98RC8nTaQr7mu2pvRc4TjR7Wyeqb7REHCuh6VzfRhd6rdXmRfFtdqjFQUFZ6GGTifZBwJ5", "network": "solana:5eykt4UsFv8P8NJdTREpY1vzqKqZKvdp", "payer": "9WEWGXzJGXb1zhxQ6CBWiF529xgSymLGADh1dSziouGw"}`
- Resource output (fields trimmed; nothing sensitive in it): `{"mint": "5HAc7Kc1gxwBwHzaGfLx6Z1k43uy2mGJRWRtckT5pump", "checked_at": "2026-12-15T20:30:02Z", "verdict": "costly", "sellable_at_all": true, "sellable_sizes": 1, "sizes": [{"sol": 0.01, "verdict": "clean", "net_multiple": 0.929332, "cost_pct": 7.07, "sellable": true, "impact_pct": 7.904, "reasons": []}], "policy": {"program": "token-2022", "transfer_fee_pct": null, "risks": []}, "pool": {"symbol": "DMR", "dex": "pumpswap", "liquidity_usd": 9673.59}}`

## Ownership reference
- The "Operator" section of https://exitreality.archlinuxonthinkpad.workers.dev/llms.txt names GitHub account [5xbb](https://github.com/5xbb) and links the source repository https://github.com/5xbb/exitreality-mcp. This proposal is submitted from the same account.

## Buyer guide
- Exact x402 v2 flow (402 PAYMENT-REQUIRED → PAYMENT-SIGNATURE → PAYMENT-RESPONSE receipt), the Solana `exact` scheme, a runnable TypeScript client snippet and the honest limits of the measurement are in https://exitreality.archlinuxonthinkpad.workers.dev/llms.txt, sections "Paying", "Paying from a client" and "Honest limits". Discovery manifests: https://exitreality.archlinuxonthinkpad.workers.dev/.well-known/x402 and https://exitreality.archlinuxonthinkpad.workers.dev/openapi.json.
