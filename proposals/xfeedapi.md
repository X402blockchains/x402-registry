# XFeedAPI

## Public project details
- Website: https://xfeedapi.com/
- Logo: https://xfeedapi.com/logo512.png
- Documentation: https://xfeedapi.com/docs/x402
- OpenAPI: https://api.xfeedapi.com/openapi.json
- Operator X: https://x.com/jqz_dev
- Ownership reference: https://xfeedapi.com/about
- Public support: support@xfeedapi.com
- Original application: https://github.com/X402blockchains/x402-registry/issues/111

## Scope
REST API for public X profiles, posts and search. Approved as a basic quote/discovery directory resource on Base mainnet, not as a facilitator or payment-verified activity listing.

## Payment terms checked
- Protocol: x402 v2, exact
- Network: Base mainnet, eip155:8453
- Asset: native USDC, 6 decimals, 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913
- Recipient in the checked live quote: 0x370a27f46fe20a3a5fb6e8259d87f3f28efd1a64
- Facilitator declared by operator: PayAI
- GET https://api.xfeedapi.com/twitter/user/info?userName=github — 0.002 USDC
- Search route declared: GET https://api.xfeedapi.com/twitter/tweet/advanced_search?query=x402&queryType=Latest — 0.004 USDC
- Discovery: https://api.xfeedapi.com/.well-known/x402

The website, canonical logo, documentation and ownership/X links were checked. The unsigned profile request returns HTTP 402 with matching Base USDC terms. The operator explicitly reports no settled mainnet calls at submission. No transaction counts, customer activity, revenue, or completed paid delivery are certified. Review date: 18 December 2026.

X402blockchains
