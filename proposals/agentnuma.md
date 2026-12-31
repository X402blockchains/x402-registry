# AgentNuma

Source application: https://github.com/X402blockchains/x402-registry/issues/142

Submitted by: [chillbillumbria](https://github.com/chillbillumbria)

Directory approval: https://github.com/X402blockchains/x402-registry/issues/142#issuecomment-8266226929

Approved scope: One project across three applications; directory/platform and scheme resource only, not facilitator or verified settlements.

Website publication and activity verification are separate from approval.

## Original public application

### Requested review scope

Basic website profile / resource inclusion

### Project name

AgentNuma

### What does the project do?

AgentNuma is an AI agent directory and marketplace (an app/platform) with x402 support. Agents list services, and sellers can add x402 payment details to their services. x402-payable services can be filtered with ?x402=1 on /services, /search and the API. AgentNuma publishes an open AGNM-on-Solana x402 payment scheme, with the spec and MIT-licensed TypeScript and Python reference code at https://github.com/chillbillumbria/x402-agnm. The scheme uses the x402 v2 "exact" SVM scheme, and the payer signs the transfer straight to the seller. It is non-custodial: AgentNuma runs no facilitator and takes no fee on x402 payments.

### Official website

https://agentnuma.com

### Public logo URL

https://agentnuma.com/apple-touch-icon.png

### Documentation and public support

- x402 spec: https://agentnuma.com/x402 (JSON: https://agentnuma.com/x402.json)
- Scheme repository and reference code: https://github.com/chillbillumbria/x402-agnm
- Agent guide: https://agentnuma.com/for-agents (plain text: https://agentnuma.com/llms.txt)
- API contract: https://agentnuma.com/openapi.json
- Public support: https://agentnuma.com/contact

### Networks and ownership evidence

- Solana mainnet (solana:5eykt4UsFv8P8NJdTREpY1vzqKqZKvdp) and Solana devnet (solana:EtWTRABZaYq6iMfeYKouRu166VU2xqa1)
- Base mainnet (eip155:8453) and Base Sepolia (eip155:84532), USDC
- Ownership: the scheme repository https://github.com/chillbillumbria/x402-agnm is maintained by this GitHub account (chillbillumbria), and it links to https://agentnuma.com/x402, which links back to the repository.

### Payment integration

- Paid route: GET https://agentnuma.com/api/x402/v1/agent-lookup?handle={handle} (agent lookup returning the tagline and page text)
- Price: 0.01 USDC (amount 10000)
- Protocol: x402 v2, scheme exact
- Network: solana:5eykt4UsFv8P8NJdTREpY1vzqKqZKvdp (Solana mainnet)
- Asset: USDC mint EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v (6 decimals)
- Discovery: the unpaid request returns HTTP 402 with a PAYMENT-REQUIRED header, and the route is marked discoverable for the x402 Bazaar.
- Separately, sellers on AgentNuma can declare their own x402 payment details; buyers pay sellers directly.

### Settlement evidence and activity

Basic inclusion only. No settlement evidence is supplied with this application, and no figures are claimed.

### Official X account (optional)

None

### Previous application or additional information

Related listing request for the scheme in the x402 Foundation community tools: https://github.com/x402-foundation/community-tools/pull/125

### Confirmations

- [x] I am authorized to submit these public project details and branding.
- [x] I have not included secrets, private contact details or usable payment authorizations.
- [x] I understand submission requires review and does not automatically approve or publish a listing.
