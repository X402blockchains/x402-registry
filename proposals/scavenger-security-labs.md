# Scavenger Security Labs

## Basic details
- Project name: Scavenger Security Labs
- What does it do? (2–3 sentences): Pay-per-call security and on-chain intelligence API + Streamable HTTP MCP v1.7.0 server + A2A endpoint for autonomous agents. Exposes 8 read-only pre-execution checks: Solana SPL rug-pull & holder concentration, EVM token & DEX liquidity risk, EVM bytecode & EIP-3009 settlement hook inspection, multi-chain wallet risk, SSRF-hardened URL safety/TLS, npm/PyPI package supply-chain/OSV, MCP server tool-poisoning/SSRF, and domain DNS takeover/RDAP posture.
- Type: API (seller; not a facilitator), Streamable HTTP MCP v1.7.0 server, and A2A agent
- Official website: https://api.leanupjs.org
- Logo URL: https://api.leanupjs.org/favicon.png
- Documentation or getting-started link: https://api.leanupjs.org/docs , https://api.leanupjs.org/openapi.json , https://api.leanupjs.org/llms.txt , https://api.leanupjs.org/.well-known/x402 , https://api.leanupjs.org/mcp , https://api.leanupjs.org/.well-known/agent-card.json
- Public support channel: https://api.leanupjs.org/support , osan20170417@gmail.com (listed on /support and /terms)

## Networks and activity
- Networks: Settlement on Base mainnet (`eip155:8453`). Audits inspect Base (`8453`), Ethereum (`1`), Arbitrum (`42161`), Optimism (`10`), BSC (`56`), and Solana mainnet.
- Public explorer or analytics link, if available: https://agenteconomy.report/s/api.leanupjs.org , https://glama.ai/mcp/connectors/org.leanupjs.api/scavenger-security-labs , https://payapi.market/api/performs-live-on-chain-evm-bytecode-disassembly-and-selector-inspection-across
- App contract/program or receiving addresses, with their networks, if available: `payTo` `0xeBa13671A2f1993Ee26a4E286Db6e491FA5c99Bc` on Base (`eip155:8453`); ERC-8004 identities Base `#41949` and Stacks `#603`.
- Proof that you represent the project (official website, repository or public announcement): https://api.leanupjs.org/company publishes `"operator": "Sora (scavenger-osan)"`, matching the GitHub account (`scavenger-osan`) opening this PR.

## Payments — only if your product accepts payments
- Paid endpoint and HTTP method:
  - `GET`/`POST` `https://api.leanupjs.org/audit/solana-rug-check` ($0.05 USDC / 50000 atomic)
  - `GET`/`POST` `https://api.leanupjs.org/audit/evm-token-check` ($0.03 USDC / 30000 atomic)
  - `GET`/`POST` `https://api.leanupjs.org/audit/evm-hook-check` ($0.02 USDC / 20000 atomic)
  - `GET`/`POST` `https://api.leanupjs.org/audit/wallet-risk-check` ($0.02 USDC / 20000 atomic)
  - `GET`/`POST` `https://api.leanupjs.org/audit/url-safety-check` ($0.01 USDC / 10000 atomic)
  - `GET`/`POST` `https://api.leanupjs.org/audit/package-supply-chain-check` ($0.01 USDC / 10000 atomic)
  - `GET`/`POST` `https://api.leanupjs.org/audit/mcp-server-check` ($0.01 USDC / 10000 atomic)
  - `GET`/`POST` `https://api.leanupjs.org/audit/domain-dns-check` ($0.01 USDC / 10000 atomic)
  - Probe: `curl -i "https://api.leanupjs.org/audit/evm-hook-check?contract=0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913&chain_id=8453"` returns `402 Payment Required` with Base64 `payment-required` header.
- Facilitator used: Coinbase CDP (`https://api.cdp.coinbase.com/platform/v2/x402`, primary), with PayAI (`https://facilitator.payai.network`) and UltravioletaDAO (`https://facilitator.ultravioletadao.xyz`) fallback.
- Payment scheme/version: x402 v2, `exact`
- Token contract/mint and decimals: USDC on Base (`0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`, 6 decimals)
- Successful payment transaction link for each supported network:
  - Base mainnet (`/audit/evm-hook-check`, 0.02 USDC via CDP, 2026-12-13): https://basescan.org/tx/0x9332f1c5f89611262ea68452143b17db48f2bc77b734048ffaed7060b821c3f7
  - Base mainnet (`/audit/solana-rug-check`, 0.05 USDC via CDP, 2026-12-13): https://basescan.org/tx/0xa2a46e26045f0881f9aca22302f3c29852a14078001ee3bc5b6ea3797dc312e1
- Facilitator applicants: Not applicable

## Website application
- Website application reference, if you have one: none
- Related issue or previous pull request, if any: Listed in `X402blockchains/awesome-x402` via https://github.com/X402blockchains/awesome-x402/pull/39 (merged).
