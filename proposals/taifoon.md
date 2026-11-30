# Taifoon

## Basic details
- Project name: Taifoon
- What does it do? (2–3 sentences): Pay-per-call x402 endpoints for AI agents: OpenAI-compatible chat completions, crypto and futures prices from a replayable 1-minute tape, on-chain reads and yes/no forecasts. A paid answer is checked by code before the payment settles, and an answer that fails its check is not charged. No account or API key: the first call returns the 402 terms.
- Type: API
- Official website: https://www.taifoon.io
- Logo URL: https://www.taifoon.io/taifoon-logo-512.png
- Documentation or getting-started link: https://www.taifoon.io/docs/guides/pay-in (buyer headers, receipts and recovery: section "After you pay"; the same text is under "Buyer instructions" below)
- Public support channel: info@taifoon.io
- Official X profile: https://x.com/taifoon_io (linked from the footer of www.taifoon.io)

## Networks and activity
- Networks requested in this application (all mainnet): Base (`eip155:8453`), Arc (`eip155:5042`), Robinhood Chain (`eip155:4663`). Each has a retained purchase by a wallet that is not ours, below.
- Not requested: Arbitrum One, Monad and Solana. Our 402 terms also offer them, but we hold no retained outside purchase there. The Arbitrum One payments on record were made by our own operations wallet: operator tests, not offered as evidence.
- Public explorer or analytics link, if available: https://www.x402scan.com/server/f26913ec-3a19-4935-84e7-2a040ec69545
- App contract/program or receiving addresses, with their networks, if available: `0x3574999dd4c96eB73Bd6e11D4177010C83E14f5b` (payTo) on Base, Arc and Robinhood Chain
- Proof that you represent the project (official website, repository or public announcement): the x402 discovery document on the service host (below) and the official MCP Registry namespace `io.taifoon` (domain-verified)

## Payments — only if your product accepts payments
- Canonical service: `https://coord.taifoon.dev/v1`
- Canonical discovery URL: https://coord.taifoon.dev/.well-known/x402 (every paid route, its method, words, price and terms). `https://www.taifoon.io/.well-known/x402` lists a subset and is not the canonical one.
- Paid endpoint and HTTP method (reproducible unpaid request):

  ```
  curl -si "https://coord.taifoon.dev/v1/x402/class/market.price?symbol=ETH" | head -1
  # HTTP/2 402
  curl -si "https://coord.taifoon.dev/v1/x402/class/market.price?symbol=ETH" \
    | grep -i '^payment-required:' | cut -d' ' -f2 | tr -d '\r' | base64 -d | jq '.x402Version, .accepts[].network'
  ```

  The `PAYMENT-REQUIRED` header is base64 JSON (x402 v2) with one `exact` entry per network. The paid routes of this application are `POST /v1/chat/completions/<model>` and the class routes `/v1/x402/class/<class>` listed in the discovery document.
- Facilitator used: per network, in the table below
- Payment scheme/version: x402 v2, `exact` (an x402 v1 `X-PAYMENT` header is read too)
- Token contract/mint and decimals:

  | Network | Chain id | Token | Decimals | Recipient (payTo) | Facilitator that settles | Settling sender seen on chain |
  |---|---|---|---|---|---|---|
  | Base mainnet | `eip155:8453` | USDC `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913` | 6 | `0x3574999dd4c96eB73Bd6e11D4177010C83E14f5b` | Coinbase CDP (`api.cdp.coinbase.com/platform/v2/x402`) | `0x97acce27d5069544480bde0f04d9f47d7422a016` |
  | Arc mainnet | `eip155:5042` | USDC `0x3600000000000000000000000000000000000000` (the ERC-20 interface of Arc's native USDC) | 6 | `0x3574999dd4c96eB73Bd6e11D4177010C83E14f5b` | `facilitator.ultravioletadao.xyz` | `0x103040545ac5031a11e8c03dd11324c7333a13c7` |
  | Robinhood Chain mainnet | `eip155:4663` | USDG (Global Dollar) `0x5fc5360D0400a0Fd4f2af552ADD042D716F1d168` | 6 | `0x3574999dd4c96eB73Bd6e11D4177010C83E14f5b` | `facilitator.ultravioletadao.xyz` | `0x103040545ac5031a11e8c03dd11324c7333a13c7` |

  Chain ids and decimals read on 2026-11-30 with `eth_chainId` and `decimals()` on each network's public RPC.
- Successful payment transaction link for each supported network (retained purchases by wallets that are not ours; buyer prompts and answer text are not published):

  | Network | Route and method | Amount to payTo | Time (UTC) | Settlement | Correlation |
  |---|---|---|---|---|---|
  | Base | `POST /v1/chat/completions/l3-8b-lunaris-v1` | 1000 units = 0.001 USDC | 2026-11-26 10:44:34 | https://basescan.org/tx/0x9fd17de17a43f479c794b4a266b95c0be170a71c3141e9feed101141d7726113 | ledger sale `gpu_mwxfdwqo_2bd6e78741` = the delivered completion id `chatcmpl-gpu_mwxfdwqo_2bd6e78741`; metered step `st_0f27f33dd67133ee`; the delivered answer is 2,897 characters, keccak256 `0x39bb521d3ceb9eafbbf59539671639c550ecb430e0e83bec22624bf7bee9244e`, recorded against this transaction in https://www.taifoon.io/v1/judge/decisions/decision-1795689957887-27d1a7aff6 |
  | Arc | `POST /v1/chat/completions/deepseek-v4-flash` | 1000 units = 0.001 USDC | 2026-10-29 21:30:36 | https://explorer.arc.io/tx/0x7fbe371a14f0ca573fac4337770a15050bcbd7e6821decc1327a5fecd388830b | metered step `st_6e7f039a95404e07` written 21:30:37, one chat completion delivered (answer text not retained) |
  | Robinhood Chain | `POST /v1/chat/completions/deepseek-v3.1` | 99 units = 0.000099 USDG | 2026-11-30 01:06:08 | https://explorer.chain.robinhood.com/tx/0xa6c09e49c23af7e98cb953b5d560b308526668bbf2b2f8e07737e75a2338a590 | ledger sale `gpu_mx2khg1g_a65a2505c9` = the delivered completion id `chatcmpl-gpu_mx2khg1g_a65a2505c9`; metered step `st_75003c18107fb9bf` written in the same second (answer text not retained) |

  Decoded receipt, the same for each row: the transaction's ERC-20 `Transfer` moves exactly the amount above from the buyer's address to payTo, and the paid answer carried `PAYMENT-RESPONSE` = base64 of `{"success":true,"transaction":"<the tx above>","network":"<chain id above>","payer":"<the buyer>"}`. Each receipt can be read without an explorer, for example: `curl -s -X POST https://rpc.mainnet.chain.robinhood.com -H 'content-type: application/json' --data '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionReceipt","params":["0xa6c09e49c23af7e98cb953b5d560b308526668bbf2b2f8e07737e75a2338a590"]}'`.
- Facilitator applicants: Not applicable

## Buyer instructions
- Headers: an unpaid call answers `402` with `PAYMENT-REQUIRED` (base64 JSON, x402 v2). Retry the same request with `PAYMENT-SIGNATURE` (x402 v2; `X-PAYMENT` for v1). The paid answer carries `PAYMENT-RESPONSE` (base64 JSON: `success`, `transaction`, `network`, `payer`); a metered answer also carries `x-taifoon-step`.
- Order of a paid call: the authorization is verified, the answer is produced and checked against the route's content rule, and only an answer that passes is settled and sent. An answer that fails answers `503 not_delivered` and the authorization is never used, so nothing is charged and the same request can be sent again.
- Uncertain settlement: if the connection drops, look up the authorization on its chain (a transfer from the buyer's address to payTo, or the token's `AuthorizationUsed` event for the nonce). If none appears before the authorization's `validBefore`, nothing was charged and nothing can be charged later; sign a new one. A `402` with `code: payment_refused` says why the payment was not taken.
- Lost result: if a call settled and its answer never arrived, write to info@taifoon.io with the network and the transaction. Each settlement is recorded once under its transaction, and the claim is checked against that record.

## Website application
- Website application reference, if you have one: none
- Related issue or previous pull request, if any: none

Affiliation: submitted by the Taifoon team.
