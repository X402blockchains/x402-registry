# gptenv x402 Services — Invoice Three-Way Match

## Basic details

- Project name: gptenv x402 Services
- Description: Invoice Three-Way Match compares purchase orders, goods receipts, and vendor invoices for quantity, price, and receipt discrepancies. The API returns a structured report for accounts-payable review. This proposal covers the single endpoint below.
- Type: API
- Website: https://gptenv-x402-catalog.defcronyke.workers.dev/
- Logo: https://avatars.githubusercontent.com/u/208210080?v=4
- Documentation: https://github.com/gptenv/x402-services
- Free worked example: https://gptenv-x402-catalog.defcronyke.workers.dev/invoice-three-way-match/example
- Public support: https://github.com/gptenv/x402-services/issues

## Network and activity

- Network: Base mainnet (`eip155:8453`)
- Receiving wallet: `0x8cdcbcac0453b1e94aff0ddb552d409fea6b7f9f` on Base
- Project ownership: https://github.com/gptenv/x402-services

## Payments

- Paid endpoint: `POST https://gptenv-x402-catalog.defcronyke.workers.dev/invoice-three-way-match/v1/check`
- Facilitator: [PayAI](https://facilitator.payai.network)
- Protocol: x402 v2, `exact`
- Asset and price: `0.04 USDC` (`40000` base units, 6 decimals) at `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`
- Signed verifier receipt: [`rcpt_ba7517b34d544ed6a20c`](https://lumierepaycheck.org/v1/test-receipts?id=rcpt_ba7517b34d544ed6a20c&url=https%3A%2F%2Fgptenv-x402-catalog.defcronyke.workers.dev%2Finvoice-three-way-match%2Fv1%2Fcheck). The test received HTTP 200 on 2026-12-01 at 10:49:16.759 UTC.
- Settlement: [Base transaction](https://basescan.org/tx/0xb1132fd15f72158792a96b8ef22d0d7a4f3773650fc3ddc0dac394f8aa4b0c2b). The successful transfer matches the verifier's time, asset, amount, and receiving wallet. This was an independent verifier payment.
