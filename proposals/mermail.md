# Mermail

**APIs & data** | [Website](https://mermail.app) | [Logo](https://mermail.app/brand/icon.png) | [Documentation](https://docs.mermail.app/ai/agent-marketplace) | [Discord support](https://discord.gg/ZNQWVxrErk)

Mermail gives AI agents hosted email inboxes tied to their wallets. Agents can create an inbox, search messages, save drafts and send replies over HTTP without an API key. An inbox costs $2, sending costs $0.01 per email, and reads and drafts are free.

**Project affiliation.** The [official skills documentation](https://docs.mermail.app/ai/skills) links to [Mermail's public agent integrations](https://github.com/Nudgen-Marketing/mermail-skills), where [@toannhu96 contributes](https://github.com/Nudgen-Marketing/mermail-skills/commit/7490bdff827a0ebe437859353cf4b0a11f596a6a).

## Paid API

- Create an inbox with `POST https://console.mermail.app/api/agent/v1/mailboxes` ($2). An unsigned request with JSON body `{}` returns HTTP 402 with the current offers.
- Send with `POST /api/agent/v1/mailboxes/{mailboxId}/emails` ($0.01). Replies and forwards cost the same. Reads and drafts use a zero-amount wallet challenge on supported networks.
- [API discovery](https://console.mermail.app/api) · [OpenAPI](https://console.mermail.app/openapi.json) · [Supported chains](https://docs.mermail.app/pricing/supported-chains)

## Mainnet payment evidence

[Confirmed Algorand payment](https://allo.info/tx/WS4ZMZEZVO3IBTNGYWQTIJLK27JGV2UZYJBGLJF3PLKNY5YGPULQ) · [Indexer record](https://mainnet-idx.algonode.cloud/v2/transactions/WS4ZMZEZVO3IBTNGYWQTIJLK27JGV2UZYJBGLJF3PLKNY5YGPULQ)

In round 65,545,438, the Mermail address listed below received 2 USDC (2,000,000 units of ASA 31566704). The transfer carries an `x402-payment-v2` note. Its group fee payer matches the [GoPlausible facilitator](https://facilitator.goplausible.xyz/supported) and the live mailbox quote. This verifies settlement. The public record does not establish inbox delivery or distinguish an operator test from customer activity.

## Mainnet offers

The table lists x402 v2 offers for inbox creation. All use `exact` except Incentiv. Only Algorand has a settlement example attached. Please treat other networks as pending payment verification.

| Network | Asset and decimals | Contract, mint or asset ID | Facilitator or gateway |
| --- | --- | --- | --- |
| Algorand mainnet | USDC (6) | `31566704` | GoPlausible |
| Base (8453) | USDC (6) | `0x833589fcd6edb6e08f4c7c32d4f71b54bda02913` | Circle Gateway |
| Polygon (137) | USDC (6) | `0x3c499c542cef5e3811e1192ce70d8cc03d5c3359` | Circle Gateway |
| Arbitrum One (42161) | USDC (6) | `0xaf88d065e77c8cc2239327c5edb3a432268e5831` | Circle Gateway |
| Arc (5042) | USDC (6) | `0x3600000000000000000000000000000000000000` | Circle Gateway |
| BNB Chain (56) | U (18) | `0xce24439f2d9c6a2289f741120fe202248b666666` | PayAI (default) |
| BNB Chain (56) | USD1 (18) | `0x8d0d000ee44948fc98c9b98a4fa4921476f08b0d` | PayAI (default) |
| Celo (42220) | USDC (6) | `0xcebA9300f2b948710d2653dD7B07f33A8B32118C` | api.x402.celo.org |
| Celo (42220) | USDT (6) | `0x48065fbBE25f71C9282ddf5e1cD6D6A887483D5e` | api.x402.celo.org |
| Incentiv (24101) | USDC (6) | `0x16e43840d8d79896a389a3de85ab0b0210c05685` | x402.incentiv.io (`incentiv-eoa-tx`, `incentiv-userop`) |
| Solana mainnet-beta | USDC (6) | `EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v` | Pay.sh |

### Public receiving addresses

- Algorand (`algorand:wGHE2Pwdvd7S12BL5FaOP20EGYesN73ktiC1qzkkit8=`) uses `Y3TBUHO2YD35THENZC66ZY6X4YOE3N4E4B7IMKJRQB74KBKMRNYHHMMGDY`.
- All EVM networks above use `0xe943ca6F83E4585FB64c2118d36ac325e1bF149e`.
- Solana (`solana:5eykt4UsFv8P8NJdTREpY1vzqKqZKvdp`) uses `6gL5gmFAkUqPD81DU4jtbBt1oTHyEQrD7n6ouDfHXmgE` via the separate `POST https://mermail-pay.vercel.app/api/agent/v1/mailboxes` gateway.
