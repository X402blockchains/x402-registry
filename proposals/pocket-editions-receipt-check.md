# Pocket Editions Receipt Check

## Basic details

- Project name: Pocket Editions Receipt Check
- Type: API / data
- Official website: https://pocket-editions-party-preview.cocobravebird.chatgpt.site/receipt-api
- Logo: https://pocket-editions-party-preview.cocobravebird.chatgpt.site/receipt-check.png
- Documentation: https://pocket-editions-party-preview.cocobravebird.chatgpt.site/openapi.json
- Public support: https://payhip.com/PocketEditions/contact

The API verifies the finalized net native USDC change for one public Base transaction and receiving address. It reports credits, debits, and their net amount, and can compare that amount exactly to a supplied expectation.

## Networks and proof of project ownership

- Base mainnet (eip155:8453). The official website publishes the price, usage instructions, and the free known-answer sample. The OpenAPI reference on the same origin publishes the paid endpoint.

## Payments and activity

- Paid request: GET https://pocket-editions-party-preview.cocobravebird.chatgpt.site/v1/base-usdc-receipt?example=base-net-credit
- Facilitator: PayAI. Scheme: x402 v2 exact. Price: 0.01 USDC per report.
- Circle native USDC: 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913 (six decimals). Receiving address: 0x34b8fd331dce1d321a57221e17e6297096ebf31f.
- Independent verification purchase: Settled's Scout paid 0.01 USDC and received the report. [Successful Base transaction](https://basescan.org/tx/0x4488a54a6b9d35fec09ddb62534177955b55acea7de25302f657d328fccd73cd). This payment was a verification purchase.
