# Project name

Manteclaw x402 API (Base)

## Basic details

- Project name: Manteclaw x402 API (Base)
- What does it do? (2–3 sentences): A pay-per-call crypto data API for AI agents: 233 paid endpoints on Base covering on-chain analytics, DeFi, token, wallet, oracle and market data (verified against the live catalog, 2026-12-30). Agents pay per call over the x402 protocol — no accounts, API keys or subscriptions. Standard prices are $0.01–$0.02 per call, with premium endpoints at $0.10–$0.25.
- Type: API
- Official website: https://manteclaw-x402.fly.dev/catalog
- Logo URL: https://github.com/manteclaw.png (project GitHub avatar; use is authorized)
- Documentation or getting-started link: https://manteclaw-x402.fly.dev/openapi.json
- Public support channel: https://github.com/manteclaw
- Official X account: https://x.com/Manteclaw0

## Networks and activity

- Networks: Base (eip155:8453) — this proposal requests basic resource-only inclusion for the Base rail only. The wider service also operates Solana, XRPL, Cardano and Polygon rails (1,143 paid endpoints total across five rails, 2026-12-30); those are not part of this Base proposal's requested scope.
- Public explorer or analytics link, if available: https://basescan.org/address/0xea0aad6dfa33d6ea4aec842c24d2015e3a4b3175
- App contract/program or receiving addresses, with their networks, if available: Receiving wallet 0xea0aad6dfa33d6ea4aec842c24d2015e3a4b3175 (Base)
- Proof that you represent the project (official website, repository or public announcement): Source repository https://github.com/manteclaw/manteclaw-x402 — this proposal is filed from the project's own GitHub account (github.com/manteclaw).

## Payments — only if your product accepts payments

- Paid endpoint and HTTP method: GET https://manteclaw-x402.fly.dev/defi/gas-tracker (representative endpoint; all 233 paid endpoints are listed in the catalog at https://manteclaw-x402.fly.dev/catalog and the OpenAPI document above)
- Facilitator used: Coinbase CDP / PayAI / Dexter (per live health)
- Payment scheme/version: x402 v2, scheme "exact"
- Token contract/mint and decimals: USDC 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913, 6 decimals. Additional accepted assets on Base per the live catalog: EURC, AUSD, frxUSD, and Permit2 assets USDT/DAI/GHO/USDe/RLUSD.
- Successful payment transaction links (existing evidence only; no new payment made for this review; no customer-volume claim):
  - 2026-12-04, $0.01 USDC settled to the receiving wallet, payer unidentified (not a verified customer), route not recorded in our registry for this settlement: https://basescan.org/tx/0x20be56dcb2fc87e99c3e57a5b95d8a224cd19126589b85b77930d51a8a3b574c
  - 2026-12-05, $0.01 USDC settled to the receiving wallet, payer unidentified (not a verified customer), route not recorded in our registry for this settlement: https://basescan.org/tx/0x603900d2b0236efdde6df9a5acce8b25c8030475e18d6c040a01d9c1912fdc10
  - 2026-12-05, $0.01 USDC settled to the receiving wallet, payer unidentified (not a verified customer), route not recorded in our registry for this settlement: https://basescan.org/tx/0x68b827151eb2ad1598b7b1696f3ff20364add1b10e6b52ad1100667e0672751f
  - 2026-12-01, $0.10 USDC premium-tier settlement to the receiving wallet. Correction to our earlier reply: this payer is a machine-paced catalog prober in our records, not a verified customer, and we do not claim it as customer activity: https://basescan.org/tx/0x23afccb99d908b7479c9d339f16f1678e36236c43b370c249b2d0183a32f11da
  - Result in each case: USDC transfer settled on Base to the receiving wallet at an endpoint price point. We request basic resource-only inclusion; paid-delivery/payment-activity verification is a separate scope and we make no customer-volume claim.
- Facilitator applicants: Not applicable (we are a merchant, not a facilitator)

## Website application

- Website application reference, if you have one: This PR (#47) is the application.
- Related issue or previous pull request, if any: Companion Solana proposal in this same PR.
