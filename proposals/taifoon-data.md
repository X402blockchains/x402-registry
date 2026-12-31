# Taifoon Data

## Basic details
- Project name: Taifoon Data
- What does it do? (2–3 sentences): Market and on-chain data for AI agents, paid per call with x402 and no account: the latest BTC, ETH, SOL, NQ, ES or YM price from a replayable 1-minute tape (with its time, age and sha256 digest), on-chain queries and chain reads. A price older than 180 s is never served as current, and an answer that fails its check is not charged.
- Type: API
- Official website: https://www.taifoon.io (Taifoon Data is one product host of Taifoon; the host itself serves the API and its discovery document)
- Logo URL: https://www.taifoon.io/taifoon-logo-512.png
- Documentation or getting-started link: https://data.taifoon.dev/.well-known/x402 (routes, methods, prices and terms) and https://www.taifoon.io/docs/guides/pay-in (paying, headers and recovery)
- Public support channel: info@taifoon.io
- Official X profile: https://x.com/taifoon_io

## Networks and activity
- Networks requested in this application (mainnet): Base (`eip155:8453`) and Arc (`eip155:5042`). Each has a retained purchase by a wallet that is not ours, below. The 402 terms also offer other networks; they are not requested here.
- Public explorer or analytics link, if available: none for this host yet
- App contract/program or receiving addresses, with their networks, if available: `0x3574999dd4c96eB73Bd6e11D4177010C83E14f5b` (payTo) on Base (`eip155:8453`) and Arc (`eip155:5042`)
- Proof that you represent the project (official website, repository or public announcement): the x402 discovery document on this host, https://data.taifoon.dev/.well-known/x402, which names the same payTo as the Taifoon listing (PR #39), and the official MCP Registry namespace `io.taifoon` (domain-verified)

## Payments — only if your product accepts payments
- Paid endpoints and HTTP methods: `GET https://data.taifoon.dev/v1/x402/class/market.price?symbol=ETH`, `GET .../data.onchain_query`, `GET .../chain.read`
- Canonical discovery URL: https://data.taifoon.dev/.well-known/x402
- Reproducible unpaid request: `curl -si "https://data.taifoon.dev/v1/x402/class/market.price?symbol=ETH"` answers `402` with a `PAYMENT-REQUIRED` header (base64 JSON, x402 v2, one `exact` entry per network)
- Facilitator used: per network, below
- Payment scheme/version: x402 v2, `exact` (an x402 v1 `X-PAYMENT` header is read too)
- Token contract/mint and decimals:

  | Network | Chain id | Token | Decimals | Recipient (payTo) | Facilitator |
  |---|---|---|---|---|---|
  | Base mainnet | `eip155:8453` | USDC `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913` | 6 | `0x3574999dd4c96eB73Bd6e11D4177010C83E14f5b` | Coinbase CDP |
  | Arc mainnet | `eip155:5042` | USDC `0x3600000000000000000000000000000000000000` | 6 | `0x3574999dd4c96eB73Bd6e11D4177010C83E14f5b` | `facilitator.ultravioletadao.xyz` |

- Successful payment transaction link for each supported network (retained purchases; buyer inputs and answer text are not published):

  | Network | Route and method | Amount to payTo | Time (UTC) | Settlement | Correlation |
  |---|---|---|---|---|---|
  | Base | `GET /v1/x402/class/market.price` | 1714 units = 0.001714 USDC | 2026-11-29 01:19:35 | https://basescan.org/tx/0xf6fb10dd86adc596cd5df2c284f4f2b0b8296337ebc05d2541282ab447e87f25 | settled through CDP after the answer passed its content check; the answer body is not retained (each price names the tape bar it came from, replayable with one GET) |
  | Arc | `GET /v1/x402/class/market.price` | 3000 units = 0.003 USDC | 2026-10-19 15:55:57 | https://explorer.arc.io/tx/0xc91eaed2c4e26e709a8fac2cc6619f2113bfde9c54bce37614e3dd35178022e2 | settled after the answer passed its content check; the answer body is not retained |

  The same route is served at `https://coord.taifoon.dev/v1/...`, where these purchases were made; this host answers it with the same terms and payTo. Each transaction's ERC-20 `Transfer` moves exactly the amount above to payTo.
- Routes without a retained purchase, listed but not offered as payment evidence: `data.onchain_query`, `chain.read`. The evidenced paid route of this host is `market.price` only.
- Facilitator applicants: Not applicable

## Buyer instructions
- Headers: an unpaid call answers `402` with `PAYMENT-REQUIRED` (base64 JSON, x402 v2). Retry the same request with `PAYMENT-SIGNATURE` (`X-PAYMENT` for v1). The paid answer carries `PAYMENT-RESPONSE` (base64 JSON: `success`, `transaction`, `network`, `payer`).
- A paid answer is produced and checked before the payment settles. An answer that fails its check answers `503 not_delivered` and the authorization is never used, so nothing is charged.
- Uncertain settlement: after a dropped connection, look up the authorization on its chain. If it is unused at its `validBefore`, nothing was or can be charged; sign a new one.
- Lost result: write to info@taifoon.io with the network and the transaction. Each settlement is recorded once under its transaction.
- Full text: https://www.taifoon.io/docs/guides/pay-in#after-you-pay

## Website application
- Website application reference, if you have one: none
- Related issue or previous pull request, if any: X402blockchains/x402-registry#39 (Taifoon, the operator of this host)

Affiliation: submitted by the Taifoon team.
