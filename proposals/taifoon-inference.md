# Taifoon Inference

## Basic details
- Project name: Taifoon Inference
- What does it do? (2–3 sentences): Model calls for AI agents: OpenAI-compatible chat completions over open-weight models (deepseek, qwen, gemma, glm, gpt-oss and others), with streaming, tools and JSON mode. Pay per call with x402, no account and no API key. A paid answer is checked before the payment settles, and an answer that fails is not charged.
- Type: API
- Official website: https://www.taifoon.io (Taifoon Inference is one product host of Taifoon; the host itself serves the API and its discovery document)
- Logo URL: https://www.taifoon.io/taifoon-logo-512.png
- Documentation or getting-started link: https://inference.taifoon.dev/.well-known/x402 (routes, methods, prices and terms) and https://www.taifoon.io/docs/guides/pay-in (paying, headers and recovery)
- Public support channel: info@taifoon.io
- Official X profile: https://x.com/taifoon_io

## Networks and activity
- Networks requested in this application (mainnet): Base (`eip155:8453`) and Arc (`eip155:5042`). Each has a retained purchase by a wallet that is not ours, below. The 402 terms also offer other networks; they are not requested here.
- Public explorer or analytics link, if available: none for this host yet
- App contract/program or receiving addresses, with their networks, if available: `0x3574999dd4c96eB73Bd6e11D4177010C83E14f5b` (payTo) on Base (`eip155:8453`) and Arc (`eip155:5042`)
- Proof that you represent the project (official website, repository or public announcement): the x402 discovery document on this host, https://inference.taifoon.dev/.well-known/x402, which names the same payTo as the Taifoon listing (PR #39), and the official MCP Registry namespace `io.taifoon` (domain-verified)

## Payments — only if your product accepts payments
- Paid endpoints and HTTP methods: `POST https://inference.taifoon.dev/v1/x402/class/inference.metered` (OpenAI chat body, `model` names the model), `POST .../inference.chat`, `POST .../text.generate`, `GET .../text.tweet`
- Canonical discovery URL: https://inference.taifoon.dev/.well-known/x402
- Reproducible unpaid request: `curl -si -X POST https://inference.taifoon.dev/v1/x402/class/inference.metered -H 'content-type: application/json' -d '{"messages":[{"role":"user","content":"hi"}]}'` answers `402` with a `PAYMENT-REQUIRED` header (base64 JSON, x402 v2, one `exact` entry per network)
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
  | Base | `POST /v1/x402/class/inference.metered` | 1512 units = 0.001512 USDC | 2026-11-26 05:52:03 | https://basescan.org/tx/0xc006e6288e1d7b2fb73f93dc433bfade29c111cf326c5c77cd7050139770973c | completion id `chatcmpl-gpu_mwx4xpqx_d4716bc048` = ledger sale `gpu_mwx4xpqx_d4716bc048`; delivered answer 2,485 characters, keccak256 `0xb74cc4ad13447aa2827954d7663b42f848c838835f65ce163afad718805fced5`, recorded against this tx in https://www.taifoon.io/v1/judge/decisions/decision-1795672857036-e03de7ccb1 |
  | Arc | `POST /v1/x402/class/inference.metered` | 1000 units = 0.001 USDC | 2026-10-14 17:00:33 | https://explorer.arc.io/tx/0x2fcabd9ceb1fc9d1db91d56d20754d5a9bf564852fe6817106809d3b001b23f9 | metered step `st_fcd4134d0b454123` written 17:00:34 (answer text not retained) |

  The same route is served at `https://coord.taifoon.dev/v1/...`, where these purchases were made; this host answers it with the same terms and payTo. Each transaction's ERC-20 `Transfer` moves exactly the amount above to payTo.
- Routes without a retained purchase, listed but not offered as payment evidence: `inference.chat`, `text.generate`, `text.tweet`.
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
