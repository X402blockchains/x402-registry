# Agent Evidence Utility

## Project and links

Agent Evidence Utility provides pay-per-call data preparation for agents. This proposal covers one CSV import preparation route. It maps vendor headers to a declared schema, applies explicit transformations, validates rows and returns typed JSON.

- Website: https://agent-evidence-extractor.defcronyke.workers.dev/
- Logo: https://agent-evidence-extractor.defcronyke.workers.dev/favicon.svg
- Documentation: https://agent-evidence-extractor.defcronyke.workers.dev/examples/csv-import-ready
- Public support and operator reference: https://github.com/defcron and https://gist.github.com/defcron/0469be2f22e40bbfe98eff5dfdcec8fe
- Public resource manifest: https://agent-evidence-extractor.defcronyke.workers.dev/.well-known/x402

## Base payment terms

- Resource: `POST https://agent-evidence-extractor.defcronyke.workers.dev/v1/csv-import-ready`
- Protocol: x402 v2, exact scheme. The production configuration uses the PayAI facilitator at https://facilitator.payai.network.
- Base mainnet (`eip155:8453`).
- Asset: USDC `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`, six decimals.
- Price: 0.005 USDC, or 5,000 atomic units.
- Current advertised receiver: `0x8CDcbCAC0453b1e94aFf0DDB552d409fea6b7F9F`.

The unsigned synthetic example returns HTTP 402 and current payment terms. The example page shows the same route's expected JSON response for a reproducible synthetic input.

## Historical verification payment

The [November 13 Base receipt](https://basescan.org/tx/0x03d8cd8f2d92daa7a4402f152677b4c4312a4a1a298868fe168b6d97606a477a) records a successful 5,000-unit USDC transfer to the previous receiver, `0xc4e484e62133dadac5be498ae3f311f5b8428cce`. The operator's payment ledger records this as a PayAPI marketplace verification of the same POST route with HTTP 200. The sample on the documentation page is separate from that historical response. Settlement to the current receiver and customer demand are unverified.

Please review for inclusion in the project directory. A current paid-delivery badge would require its own verification.
