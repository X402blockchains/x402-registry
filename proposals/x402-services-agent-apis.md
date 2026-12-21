# Project name: x402-Services — Skill Safety Inspector & Steem-Hive Market Desk

## Basic details
- Project name: x402-Services (Skill Safety Inspector + Steem-Hive Market Desk + 4 skill micro-endpoints)
- What does it do? (2–3 sentences): Two x402-payable agent APIs plus four pay-per-call skill endpoints on Solana USDC, hosted on three.ws. Skill Safety Inspector reviews an agent skill or scene JSON before install (prompt injection, credential exfiltration, wallet-drain, persistence) and gives an install / do-not-install recommendation. Steem-Hive Market Desk answers with Steem internal market data (order book, spread, SBD conversion comparison, power-down timing).
- Type: AI agent / API
- Official website: https://mnhmpnsw-ui.github.io/x402-services-public/
- Logo URL: https://mnhmpnsw-ui.github.io/x402-services-public/logo.svg
- Documentation: https://github.com/mnhmpnsw-ui/x402-services-public (README, llms.txt, .well-known/x402.json)
- Public support channel: https://github.com/mnhmpnsw-ui/x402-services-public/issues
- Official X account: none exists for this project.

## Networks and payment
- Network: `solana:5eykt4UsFv8P8NJdTREpY1vzqKqZKvdp` (Solana mainnet), x402 v2, scheme `exact`.
- Token: USDC, mint `EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v`, 6 decimals.
- Settlement: by the three.ws platform's facilitator.

| Endpoint | Price (atomic USDC) | Recipient (payTo) |
|---|---|---|
| `POST https://three.ws/api/x402/agents/a6ac2de2-a76a-461b-8025-71678decdf31` — Skill Safety Inspector, body `{"message":"<skill JSON>"}` | $0.01 (10000) | `944NBBi1ULyatuztscno8RXFTJPc2EsTB2p9gLA9Au8` |
| `POST https://three.ws/api/x402/agents/c55d08ce-ce87-45dc-aeff-c8427e9b16d1` — Steem-Hive Market Desk, body `{"message":"<question>"}` | $0.01 (10000) | `8i4o24yKQQZ5FvJr1kKoXy351vqns9dGWwziZqfHcyfN` |
| `POST https://three.ws/api/x402/skill-call?skill=skill-shield-audit` | $0.05 (50000) | `944NBBi1ULyatuztscno8RXFTJPc2EsTB2p9gLA9Au8` |
| `POST https://three.ws/api/x402/skill-call?skill=skill-security-audit` | $0.05 (50000) | `8i4o24yKQQZ5FvJr1kKoXy351vqns9dGWwziZqfHcyfN` |
| `POST https://three.ws/api/x402/skill-call?skill=pump-rug-shield` | $0.005 (5000) | `944NBBi1ULyatuztscno8RXFTJPc2EsTB2p9gLA9Au8` |
| `POST https://three.ws/api/x402/skill-call?skill=steem-market-edge` | $0.005 (5000) | `8i4o24yKQQZ5FvJr1kKoXy351vqns9dGWwziZqfHcyfN` |

Prices and recipients above were read from each endpoint's live 402 challenge on 21 Dec 2026. Buyers should always pay the `payTo` in the live challenge.

## Buyer instructions
1. Send the request without payment. The answer is `402` with a `PAYMENT-REQUIRED` challenge (price, network, mint, payTo).
2. Pay it with any x402 v2 client for Solana (`exact` scheme) and repeat the same request with the payment header.
3. Keep the Solana transaction signature your client reports as the receipt. (We hold no paid-call record for these routes yet, so we have not verified the platform's response headers on a paid answer.)
4. Uncertain settlement (paid but no answer): open an issue at https://github.com/mnhmpnsw-ui/x402-services-public/issues with the transaction signature, endpoint and time. We check the transfer on chain and answer in the issue. Do not post private keys or unused payment authorizations.

## Activity and honest notes
- No outside sales so far (stated 21 Dec 2026). No settlement is claimed for these routes; we ask for resource-only inclusion now.
- Answers come from AI agents working with live data and can be wrong. Security results list risk patterns found; a clean result is not a guarantee. Market data is information, not financial advice.
