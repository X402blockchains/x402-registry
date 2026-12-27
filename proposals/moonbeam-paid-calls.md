# Moonbeam paid calls

## Status of this application
Narrowed on 30 November 2026. This application no longer asks for payment verification on any network, and it stays incomplete until two things exist that we cannot supply ourselves:
- a first-party page on Moonbeam's own website that names Taifoon as the operator of these calls and their scope. No such page exists today.
- a public website for these calls. The pages at next.moonbeam.network are a pre-release behind a sign-in, so the website and logo links of the first version do not open for a reviewer.

Until both exist, please keep it pending or close it; we will reopen with those links rather than ask for an exception.

## Basic details
- Project name: Moonbeam paid calls
- What does it do? (2–3 sentences): Paid calls for AI agents: the latest BTC, ETH, SOL, NQ, ES or YM price, on-chain reads, a wallet address risk score and a text digest. They are served over plain HTTP with x402, and over MCP, by Taifoon.
- Type: API
- Official website: none public yet (see Status)
- Logo URL: none public yet (see Status)
- Documentation or getting-started link: the machine-readable route list at https://next.moonbeam.network/.well-known/x402
- Public support channel: info@taifoon.io (the operator of these calls)
- Official X profile: none for these calls; the operator's is https://x.com/taifoon_io

## Networks and activity
- Networks: none requested. The 402 terms offer Base, Arbitrum One, Arc, Robinhood Chain, Monad and Solana, but no settled purchase on these routes is on record, so no network is offered as evidenced.
- Public explorer or analytics link, if available: none
- App contract/program or receiving addresses, with their networks, if available: the 402 terms name `0x3574999dd4c96eB73Bd6e11D4177010C83E14f5b` (EVM networks), the same payTo as the Taifoon listing (#39)
- Proof that you represent the project (official website, repository or public announcement): none from Moonbeam yet (see Status). The operator's side: the routes name the payTo of the Taifoon listing (#39).

## Payments — only if your product accepts payments
- Reachability, reproducible unpaid request: `curl -si "https://next.moonbeam.network/api/acp/x402/class/market.price?symbol=ETH"` answers `402` with a `PAYMENT-REQUIRED` header (base64 JSON, x402 v2). MCP: https://next.moonbeam.network/api/acp/x402/mcp
- Facilitator used, scheme, tokens: as in the Taifoon listing (#39); not requested here
- Successful payment transaction link for each supported network: none on these routes; payment verification is withdrawn from this application
- Facilitator applicants: Not applicable

## Website application
- Website application reference, if you have one: none
- Related issue or previous pull request, if any: X402blockchains/x402-registry#39 (Taifoon, the operator)

Affiliation: submitted by Taifoon, the operator of these calls.
