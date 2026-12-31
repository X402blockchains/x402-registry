# RuleBench Studio

Source application: https://github.com/X402blockchains/x402-registry/issues/143

Submitted by: [gilmarGNJ](https://github.com/gilmarGNJ)

Directory approval: https://github.com/X402blockchains/x402-registry/issues/143#issuecomment-8266225766

Approved scope: Basic Base API profile; no independent activity claim.

Website publication and activity verification are separate from approval.

## Original public application

### Requested review scope

Basic website profile / resource inclusion

### Project name

RuleBench Studio

### What does the project do?

We provide pay-per-report HTTP APIs for procurement, operations and finance agents. A buyer can check French activity classifications, look up references to French product recall notices, compare Brazilian food imports, choose a shipping carton, find shared work hours or reconcile USDC receipts on Base. Our local MCP demo uses fictional records and cannot authorize purchases.

### Official website

https://rulebench-agents.gilmargnj.chatgpt.site/buy

### Public logo URL

https://rulebench-agents.gilmargnj.chatgpt.site/mark.svg

### Documentation and public support

[Catalog and input examples](https://rulebench-agents.gilmargnj.chatgpt.site/v1/catalog) · [OpenAPI](https://rulebench-agents.gilmargnj.chatgpt.site/openapi.json) · [Payment, recovery and privacy](https://rulebench-agents.gilmargnj.chatgpt.site/buy#terms) · [Contact RuleBench Studio](https://gilmargnj.github.io/rulebench-examples/studio/en/#contact)

### Networks and ownership evidence

Base mainnet only (chain ID 8453, eip155:8453). [Our public example repository](https://github.com/gilmarGNJ/french-supplier-mcp#readme) links to the same API host. The site [publishes the recipient](https://rulebench-agents.gilmargnj.chatgpt.site/.well-known/aipaygen-x402.txt).

### Payment integration

x402 v2 exact with USDC on Base (6 decimals, `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`). PayAI facilitates verification and settlement. The receiving address for all nine routes is `0xA5280bb43572dcBEE3Aa29F75467c35bDB3578b1`. The [discovery manifest](https://rulebench-agents.gilmargnj.chatgpt.site/.well-known/x402) lists payment terms. Each unsigned request with valid inputs returns a 402 quote.

| Method | Route | USDC per report |
| --- | --- | ---: |
| GET | /v1/france/naf | 0.04 |
| POST | /v1/france/naf-check | 0.15 |
| POST | /v1/france/nace-check | 0.50 |
| POST | /v1/france/recall-notices | 0.05 |
| GET | /v1/brazil/imports | 0.25 |
| POST | /v1/logistics/carton | 0.05 |
| GET | /v1/work-hours | 0.02 |
| POST | /v1/base/receipt | 0.04 |
| POST | /v1/base/reconcile | 0.20 |

### Settlement evidence and activity

[One existing settlement](https://base.blockscout.com/tx/0x224e1c00faa9e3da527759a41f2ca20a2087c51a8865ebcd6c70fbeccd3b24b9) for GET /v1/france/naf, 0.04 USDC on Base, 31 December 2026 at 17:21:41 UTC. This was an automated technical test by [Settled](https://settled.tools/v1/deliveries). The tester reported 898 bytes of JSON and a verdict of `as_advertised`. We are requesting a basic profile only. We make no claim of independent customer demand from this test.

### Official X account (optional)

None

### Previous application or additional information

First application for this project.

### Confirmations

- [x] I am authorized to submit these public project details and branding.
- [x] I have not included secrets, private contact details or usable payment authorizations.
- [x] I understand submission requires review and does not automatically approve or publish a listing.
