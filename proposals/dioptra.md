# Dioptra

## Basic details
- Project name: Dioptra
- What does it do? (2–3 sentences): Pay-per-call x402 API on the XRP Ledger (priced in USD, paid in RLUSD) that returns token and issuer risk data for AI agents: issuer flags (clawback/freeze), issuer rule changes, exit capacity, and a 0–100 risk report. Also offers a hosted MCP endpoint (https://api.dioptraxrpl.com/mcp) and a free sample (https://api.dioptraxrpl.com/v1/sample). Every reading is Ed25519-signed. Risk data, not financial advice.
- Type: API / MCP server
- Official website: https://dioptraxrpl.com
- Logo URL: https://dioptraxrpl.com/assets/apple-touch-icon.png
- Documentation or getting-started link: https://api.dioptraxrpl.com/llms.txt
- Agent discovery & docs: https://api.dioptraxrpl.com/llms.txt | https://api.dioptraxrpl.com/.well-known/x402 | https://api.dioptraxrpl.com/openapi.json | https://api.dioptraxrpl.com/.well-known/agent.json | https://api.dioptraxrpl.com/.well-known/mcp.json
- Public support channel: https://x.com/dioptraxrpl

## Networks and activity
- Networks: XRP Ledger mainnet (`xrpl:0`)
- Public explorer or analytics link, if available: https://livenet.xrpl.org/accounts/rJaKCVGA9YKVbQADKfVSFLQANyQkZeBzjb
- App contract/program or receiving addresses, with their networks, if available: `rJaKCVGA9YKVbQADKfVSFLQANyQkZeBzjb` (XRP Ledger mainnet, `xrpl:0`)
- Proof that you represent the project (official website, repository or public announcement): https://dioptraxrpl.com and the GitHub profile https://github.com/dioptraxrpl (website listed on the profile: dioptraxrpl.com)

## Payments — only if your product accepts payments
- Paid endpoint and HTTP method: `GET https://api.dioptraxrpl.com/v1/token/flags` ($0.005), `GET https://api.dioptraxrpl.com/v1/token/exit-capacity` ($0.01), `GET https://api.dioptraxrpl.com/v1/issuer/changes` ($0.01), `GET https://api.dioptraxrpl.com/v1/token/report` ($0.02). An unpaid request returns HTTP 402 with the payment requirements.
- Facilitator used: https://xrpl-facilitator-mainnet.t54.ai
- Payment scheme/version: `exact` (x402 v2)
- Token contract/mint and decimals: RLUSD issued by `rMxCKbEDwqr76QuheSUMdEGf4B9xJ8m5De` on the XRP Ledger (currency code `524C555344000000000000000000000000000000`)
- Successful payment transaction link for each supported network: https://livenet.xrpl.org/transactions/AD7A2AF703545CDA5D05FA239FFE00F9F188E1C42BE514876B04445C6CCE57D9 (XRP Ledger mainnet, 0.005 RLUSD, an operator test settlement from the Dioptra team on 2026-12-13)
- Facilitator applicants: public supported/verify/settle URLs and signer/relayer addresses: Not applicable

## Website application
- Website application reference, if you have one: Not applicable
- Related issue or previous pull request, if any: None
