# All AI Data API — document, invoice and finance tools over MCP and x402

## Listing scope and official links

- Project name: All AI Data API
- Description: Hosted MCP server and HTTP API from All AI LLC. Tools for invoice and quote PDFs, template fill, fillable business documents, SEPA and NACHA payment files, IBAN and VAT validation and finance calculators. Fixed price per tool; 3 free calls a day, then prepaid credits or x402 USDC on Base.
- Type: API / MCP service
- Official website: https://allai-api.allaihq.workers.dev/
- Logo: https://raw.githubusercontent.com/aifusionone/allai-mcp/main/assets/logo-400.png
- Documentation: https://allai-api.allaihq.workers.dev/ (OpenAPI: https://allai-api.allaihq.workers.dev/openapi.json, llms.txt: https://allai-api.allaihq.workers.dev/llms.txt)
- Public repository: https://github.com/aifusionone/allai-mcp
- Public support: ops@allaiforms.com and https://github.com/aifusionone/allai-mcp/issues
- Official MCP Registry name: `com.allaiforms/allai-api`
- Remote MCP endpoint: https://allai-api.allaihq.workers.dev/mcp (streamable HTTP; 30 tools on the default endpoint)
- Affiliation: operated by All AI LLC; this proposal is submitted by the operator.

## Payment terms

- Network: Base mainnet (`eip155:8453`).
- Protocol: x402 v2 `exact`.
- Asset: canonical Base USDC `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`, six decimals.
- Pay-to address: `0x117B9c82E4c51a59E06e23683423Af3Ad746Cf6C`.
- Pricing: fixed per tool, shown in the 402 response before payment. Example: `GET https://allai-api.allaihq.workers.dev/v1/tools/iban_validate?iban=DE89370400440532013000` returns an x402 402 with `amount` `5000` (0.005 USDC).
- Free tier: 3 calls a day per network; an unpaid GET returns the 402 without using it.

## Evidence

No historical paid-settlement link is claimed in this proposal. The live 402 challenge above can be checked by anyone with one unpaid request.
