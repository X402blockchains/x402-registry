# TaxRail

## Basic details
- Project name: TaxRail
- What does it do? (2–3 sentences): TaxRail is a deterministic tax-calculation, on-chain intelligence, and transaction-preparation API for AI agents across US (IRS 1099-DA, Form 8949, HIFO/SpecID, TLH) and Brazil (Lei 14.754, R$35k threshold, Lucro Real) workflows. Alongside free tax simulation previews and 1-click 0x v2 / Aave v3 execution calldata, it provides pay-per-call x402 v2 endpoints ($0.005-$0.10 Base USDC) for Pre-Trade Token Contract & DEX Liquidity Audit (`token-audit`), AI Wallet Intelligence (`wallet-intel`), Structured JSON Extraction (`extract-structured`), and Pay-per-call Gemini Reasoning (`ai-reason`).
- Type: API
- Official website: https://taxrail.online
- Official project/operator X profile: None (no official X account; public documentation and support are maintained at https://taxrail.online and https://github.com/SamuelAguiar12/taxrail)
- Logo URL: https://api.taxrail.online/favicon.ico
- Documentation or getting-started link: https://api.taxrail.online/llms.txt (OpenAPI: https://api.taxrail.online/openapi.json, SKILL.md: https://api.taxrail.online/SKILL.md)
- Public support channel: https://github.com/SamuelAguiar12/taxrail/issues

## Networks and activity
- Networks: Base
- Public explorer or analytics link, if available: https://www.x402scan.com/ (origin `https://api.taxrail.online` registered with 9 paid routes in `/.well-known/x402` and 13 MCP tools at `/mcp`)
- App contract/program or receiving addresses, with their networks, if available: Base (eip155:8453) payee `0x0202e70990d90325A1Dca322C91471Be774E4B6f`
- Proof that you represent the project (official website, repository or public announcement): Official repository https://github.com/SamuelAguiar12/taxrail (same maintainer account `SamuelAguiar12` opening this PR), OpenAPI contact/homepage `https://taxrail.online`, and `/.well-known/x402`.

## Payments — only if your product accepts payments
- Paid endpoint and HTTP method: `GET /api/v1/x402/pre-trade-check` ($0.01 USDC, 10000 atomic), `GET /api/v1/x402/br-35k-status` ($0.005 USDC, 5000 atomic), `GET /api/v1/x402/tlh-scan` ($0.01 USDC, 10000 atomic), `POST /api/v1/x402/optimize` ($0.10 USDC, 100000 atomic), `GET|POST /api/v1/x402/wallet-intel` ($0.03 USDC, 30000 atomic), `GET|POST /api/v1/x402/token-audit` ($0.02 USDC, 20000 atomic), `POST /api/v1/x402/extract-structured` ($0.02 USDC, 20000 atomic), `POST /api/v1/x402/ai-reason` ($0.01 Flash / $0.05 Pro USDC, 10000/50000 atomic), `POST /api/v1/unlock-plan` (dynamic 10% of simulated tax savings). Free: `POST /api/v1/check-tax-impact`, `POST /api/v1/borrow-vs-sell`, `POST /api/v1/classify-expense`, `POST /api/v1/prepare-execution`.
- Facilitator used: Coinbase CDP (`https://api.cdp.coinbase.com/platform/v2/x402`) primary + PayAI (`https://facilitator.payai.network`) fallback
- Payment scheme/version: x402 v2, exact
- Token contract/mint and decimals: USDC on Base, `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`, 6 decimals
- Successful payment transaction link for each supported network: https://basescan.org/tx/0x4bfee4aedd15268d9c57670e0c3ade96c7b57bb2a5764b18c9a5002433df0d1f (Base mainnet x402 v2 EIP-3009 settlement for $0.74 USDC unlocking `plan_71f4cc20-552` on $7.38 simulated tax savings)
- Facilitator applicants: Not applicable

## Website application
- Website application reference, if you have one: none
- Related issue or previous pull request, if any: Proposed entry in https://github.com/X402blockchains/awesome-x402
