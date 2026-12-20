# HumanShot GEO Probe

## Basic details

- Project name: HumanShot GEO Probe
- Type: API for developers and AI agents
- Description: HumanShot brings regional ChatGPT web search answers and source URLs into GEO analysis workflows. A request selects South Korea, Japan, or the United States and returns the answer and sources for that region.
- Official website: https://humanshot.dev/
- Logo: https://humanshot.dev/icon.png
- Documentation: https://humanshot.dev/#api
- OpenAPI: https://humanshot.dev/openapi.json
- Public project contact: https://github.com/learners-superpumped, listed by the [official agent manifest](https://humanshot.dev/.well-known/agent-manifest.json)

## Networks and activity

- Network: Solana mainnet (`solana:5eykt4UsFv8P8NJdTREpY1vzqKqZKvdp`)
- Receiving wallet: [`B8wgBM5jkBtWzkZfNnpqsazxfqpEGhxg5K5gXw385pWN`](https://explorer.solana.com/address/B8wgBM5jkBtWzkZfNnpqsazxfqpEGhxg5K5gXw385pWN)
- Representation evidence: the official manifest lists the project organization's GitHub account. [Wellknown's public record](https://wellknown.network/agents/humanshot-geo-probe/record.json) records successful DNS ownership verification for `humanshot.dev`.

## Payments

- Paid endpoint: `POST https://humanshot.dev/v1/chat`
- Price: 0.06 USDC per request, equivalent to 60,000 atomic units
- Facilitator: Coinbase Developer Platform (CDP)
- Payment scheme: x402 v2 `exact`
- Asset: Solana native USDC, mint `EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v`, 6 decimals
- Discovery: https://humanshot.dev/.well-known/x402.json
- Successful payment transaction: not yet available. The unpaid probe below verifies the published quote. Settlement, paid delivery, and activity metrics remain unverified.

```sh
curl -i -X POST https://humanshot.dev/v1/chat \
  -H 'Content-Type: application/json' \
  --data '{"prompt":"What is ChatGPT Search?","region":"jp"}'
```

The response is HTTP 402 with the current price and network in the `PAYMENT-REQUIRED` header. The probe does not make a payment or execute a search.

## Website application

- Application route: this GitHub proposal
- Requested review scope: general API/project directory listing. Review of the paid integration can follow once a successful transaction and corresponding response are available.
