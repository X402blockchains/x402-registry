# Taifoon Search

## Basic details
- Project name: Taifoon Search
- What does it do? (2–3 sentences): Web search, page scraping and yes/no forecasts for AI agents, paid per call with x402 and no account. A forecast returns p_yes, p_no, confidence and its sources; BTC, ETH and SOL price questions are modelled from a replayable price tape. A paid answer is checked before the payment settles, and an answer that fails is not charged.
- Type: API
- Official website: https://www.taifoon.io (Taifoon Search is one product host of Taifoon; the host itself serves the API and its discovery document)
- Logo URL: https://www.taifoon.io/taifoon-logo-512.png
- Documentation or getting-started link: https://search.taifoon.dev/.well-known/x402 (routes, methods, prices and terms) and https://www.taifoon.io/docs/guides/pay-in (paying, headers and recovery)
- Public support channel: info@taifoon.io
- Official X profile: https://x.com/taifoon_io

## Networks and activity
- Networks requested in this application (mainnet): Base (`eip155:8453`) and Arc (`eip155:5042`). Each has a retained purchase by a wallet that is not ours, below. The 402 terms also offer other networks; they are not requested here.
- Public explorer or analytics link, if available: none for this host yet
- App contract/program or receiving addresses, with their networks, if available: `0x3574999dd4c96eB73Bd6e11D4177010C83E14f5b` (payTo) on Base (`eip155:8453`) and Arc (`eip155:5042`)
- Proof that you represent the project (official website, repository or public announcement): the x402 discovery document on this host, https://search.taifoon.dev/.well-known/x402, which names the same payTo as the Taifoon listing (PR #39), and the official MCP Registry namespace `io.taifoon` (domain-verified)

## Payments — only if your product accepts payments
- Paid endpoints and HTTP methods: `POST https://search.taifoon.dev/v1/x402/class/mech.predict` (`{ "question": ... }`), `GET .../web.search`, `GET .../web.scrape`
- Canonical discovery URL: https://search.taifoon.dev/.well-known/x402
- Reproducible unpaid request: `curl -si -X POST https://search.taifoon.dev/v1/x402/class/mech.predict -H 'content-type: application/json' -d '{"question":"Will ETH close above 3000 USD on 2026-12-31?"}'` answers `402` with a `PAYMENT-REQUIRED` header (base64 JSON, x402 v2, one `exact` entry per network)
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
  | Base | `POST /v1/x402/class/mech.predict` | 10000 units = 0.01 USDC | 2026-10-25 15:06:09 | https://basescan.org/tx/0x6f29452311c4129693b293fc4b412a599a95284d3c0e1f1bbfece22517196ad0 | delivered answer 4,950 characters, keccak256 `0x08b9d1b83f9185053713979a54c2a2c33fc1d3429aeb6f280ba95c509c748805`, recorded against this tx in https://www.taifoon.io/v1/judge/decisions/decision-1792941334502-e310732050 |
  | Arc | `POST /v1/x402/class/mech.predict` | 10000 units = 0.01 USDC | 2026-10-14 12:01:21 | https://explorer.arc.io/tx/0x3d37ca77628a6a1492ac963e0e31fb6de161e1321af13a303cc78b7a40e19f48 | ledger usage `usage:5042:st_019c51d8b3b52ba6` written 12:01:22 (answer text not retained) |

  The same route is served at `https://coord.taifoon.dev/v1/...`, where these purchases were made; this host answers it with the same terms and payTo. Each transaction's ERC-20 `Transfer` moves exactly the amount above to payTo.
- Routes without a retained purchase, listed but not offered as payment evidence: `web.search`, `web.scrape`. The evidenced paid route of this host is `mech.predict` only.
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
