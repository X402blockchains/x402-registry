<p align="center"><img src="https://raw.githubusercontent.com/X402blockchains/x402blockchain/main/branding/github-header.svg" alt="X402blockchains" width="100%"></p>

# List your x402 facilitator

Help developers discover your facilitator on [X402blockchains](https://x402blockchains.com/facilitators).

**[Apply as a facilitator →](https://github.com/X402blockchains/x402-registry/issues/new?template=facilitator.yml)** · [Application help](https://github.com/X402blockchains/x402-registry/issues/new?template=application-help.yml)

## Six things to prepare

| Requirement | What to include |
|---|---|
| **1. Project identity** | Name, short description, official HTTPS website, working logo, documentation and public support. Link an official project/operator X account, or state **None**, and a public page or repository showing you represent the project. |
| **2. Supported payments** | Requested mainnets and chain identifiers; x402 versions/schemes; token contracts or mints and decimals; fees and access limits. Mark testnet or planned support separately. |
| **3. API and access** | Exact supported, verify and settle URLs, HTTP methods and integration instructions. Describe authentication or how access is requested; never publish a key. |
| **4. Address roles** | Public facilitator signer/relayer and any router/escrow addresses, with a source identifying their roles. Keep these separate from merchant receiving wallets. Give the first settlement date and deployment block/slot if known, plus any address rotations. |
| **5. Settlement evidence** | Existing successful settlement explorer links for each requested mainnet, identifying the chain, asset, amount, merchant recipient and facilitator attribution. Label operator tests and external purchases honestly. |
| **6. Buyer and integration instructions** | Explain how to integrate, handle failed/pending settlement and recover a lost result without paying twice. Link the relevant public documentation. |

Protected or private facilitators can apply. Explain their access restrictions and public evidence; review access should use a private channel, not credentials posted to GitHub. If a field does not apply, explain why. A service that uses somebody else’s facilitator should use the [project/API application](https://github.com/X402blockchains/x402-registry/issues/new?template=project.yml).

## Apply in three steps

1. Sign in to GitHub and open the **[facilitator form](https://github.com/X402blockchains/x402-registry/issues/new?template=facilitator.yml)**.
2. Complete the six required fields and submit the issue. No fork, pull request or payment is needed to apply.
3. Keep that issue as your application. Reply there with any requested corrections. If you already applied, update your existing thread instead of creating a duplicate.

If the form will not open, [create a blank issue](https://github.com/X402blockchains/x402-registry/issues/new) titled `[Facilitator] Your name` and use the six sections above. Existing proposal PRs remain valid.

## Transactions and volume on the website

To connect activity later, provide a public read-only statistics/history API or verifiable export, if available. Identify the network, tracked addresses, UTC period, assets, measurement definition and update frequency. Explain batches, routers and signer changes so settlement counts are not confused with merchant transfers or API calls. Unknown figures remain unavailable rather than being invented.

A live API or a wallet transfer alone does not prove completed facilitator settlement. Public evidence must support the scope requested. Never make a new payment only to satisfy a review request.

## After submission

**Application → review and corrections → approval → website publication → activity connection**

Approval, merging a PR, website publication and activity indexing are separate steps. Maintainers record the supported networks and evidence reviewed. Inclusion is not a security audit or a guarantee of placement, activity coverage or review time.

Keep passwords, API keys, seed phrases, private keys, customer data and usable signed authorizations out of public submissions.

[Browse applications](https://github.com/X402blockchains/x402-registry/issues) · [Facilitator directory](https://x402blockchains.com/facilitators) · [General listing guide](https://github.com/X402blockchains/x402blockchain/blob/main/docs/LISTING-GUIDE.md)
