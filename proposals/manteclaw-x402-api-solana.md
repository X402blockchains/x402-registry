# Project name

Manteclaw x402 API (Solana)

## Basic details

- Project name: Manteclaw x402 API (Solana)
- What does it do? (2–3 sentences): A pay-per-call crypto data API for AI agents: 227 paid endpoints on Solana covering Solana chain, token, wallet, DEX, DeFi, oracle and market data (verified against the live catalog, 2026-12-30). Agents pay per call over the x402 protocol — no accounts, API keys or subscriptions. Standard prices are $0.01–$0.02 per call, with premium endpoints at $0.10–$0.25.
- Type: API
- Official website: https://manteclaw-x402-solana.fly.dev/catalog
- Logo URL: https://github.com/manteclaw.png (project GitHub avatar; use is authorized)
- Documentation or getting-started link: https://manteclaw-x402-solana.fly.dev/openapi.json
- Public support channel: https://github.com/manteclaw
- Official X account: https://x.com/Manteclaw0

## Networks and activity

- Networks: Solana (solana:5eykt4UsFv8P8NJdTREpY1vzqKqZKvdp) — this proposal requests basic resource-only inclusion for the Solana rail only. The wider service also operates Base, XRPL, Cardano and Polygon rails (1,143 paid endpoints total across five rails, 2026-12-30); those are not part of this Solana proposal's requested scope.
- Public explorer or analytics link, if available: https://solscan.io/account/Bkd6W9THp8qKgCYcamEkYx4Rk6TTHkUnRsegMaDZXwz2
- App contract/program or receiving addresses, with their networks, if available: Receiving wallet Bkd6W9THp8qKgCYcamEkYx4Rk6TTHkUnRsegMaDZXwz2 (Solana)
- Proof that you represent the project (official website, repository or public announcement): Source repository https://github.com/manteclaw/manteclaw-x402 — this proposal is filed from the project's own GitHub account (github.com/manteclaw).

## Payments — only if your product accepts payments

- Paid endpoint and HTTP method: GET https://manteclaw-x402-solana.fly.dev/defi/gas-tracker (representative endpoint; all 227 paid endpoints are listed in the catalog at https://manteclaw-x402-solana.fly.dev/catalog and the OpenAPI document above)
- Facilitator used: PayAI (https://facilitator.payai.network)
- Payment scheme/version: x402 v2, scheme "exact"
- Token contract/mint and decimals: USDC EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v, 6 decimals. Additional accepted stablecoin assets on Solana per the live catalog include EURC and USD1.
- Successful payment transaction link for each supported network: None claimed. Solana is explicitly without verified customer settlements: we make no customer-settlement or customer-volume claim for Solana, and any operator test settlements are operator tests only, not customer activity. We request basic resource-only inclusion for Solana; paid-delivery/payment-activity verification is a separate scope.
- Facilitator applicants: Not applicable (we are a merchant, not a facilitator)

## Website application

- Website application reference, if you have one: This PR (#47) is the application.
- Related issue or previous pull request, if any: Companion Base proposal in this same PR.
