<p align="center"><img src="https://raw.githubusercontent.com/X402blockchains/x402blockchain/main/branding/github-header.svg" alt="X402blockchains" width="100%"></p>

# List your agent or app

Bring your AI agent, app, API or payment facilitator to [X402blockchains](https://x402blockchains.com). Projects on Base, Solana, BNB Chain, Arc and other networks can apply.

[Apply with the project form →](https://github.com/X402blockchains/x402-registry/issues/new?template=project.yml)

[Facilitator application](https://github.com/X402blockchains/x402-registry/issues/new?template=facilitator.yml) · [Arc listings](https://github.com/X402blockchains/arc-x402-registry/issues/new/choose) · [Solana listings](https://github.com/X402blockchains/x402-solana-registry/issues/new/choose) · [Application help](https://github.com/X402blockchains/x402-registry/issues/new?template=application-help.yml)

## Three easy steps

1. Sign in to your GitHub account and open the project form above. You do not need repository write access, a fork, a code upload, a payment or a private submission key.
2. Complete the fields and select Submit new issue. Your issue is the application; you do not need to open a separate pull request.
3. Keep the issue link. Maintainers review the details and ask for anything missing in that same thread. Reply there with corrections rather than opening a duplicate.

If the website's Apply button brings you to the X402blockchains GitHub profile, use the Apply for a listing link at the top of that profile. You can also open the direct form above.

If a form does not open, [open a blank issue](https://github.com/X402blockchains/x402-registry/issues/new), title it `[Listing] Your project name`, and include the details listed below. For a technical error, use [Application help](https://github.com/X402blockchains/x402-registry/issues/new?template=application-help.yml) with the affected public URL and error text. Remove secrets and personal information from screenshots.

Existing proposal pull requests remain valid. Contributors who prefer a PR can fork this repository, add `proposals/your-project.md` using the fields below, and open a pull request. An issue application and a proposal PR are alternative submission routes.

Using the website application too? Copy your pull-request link and paste it into your website application. Both should describe the same project. A submitted form or pull request does not automatically publish a listing.

## What should I provide?

Working through a review comment? Use the [listing-completion checklist and reply format](docs/LISTING-COMPLETION.md). It separates a basic website profile from developer-resource, facilitator and payment-activity review.

| Every project | Only when applicable |
|---|---|
| Project name and a short description | App contracts, program IDs or receiving wallets, with network names |
| Official website and a working logo | Public activity or analytics links |
| Documentation or a getting-started page | Paid API endpoints and a successful payment link |
| Supported networks and a public support channel | Facilitator details for products that use x402 payments |
| A public link showing you represent the project | A website application reference or related issue |

An agent does not need to accept payments to apply. Write Not applicable in the payment section if it does not. Missing activity data is not zero usage: transaction and wallet figures appear only after a reliable feed is connected.

## List your payment facilitator

**[Read the short facilitator requirements →](FACILITATOR-LISTING.md)** · **[Apply as a facilitator →](https://github.com/X402blockchains/x402-registry/issues/new?template=facilitator.yml)**

Prepare your project links and ownership, supported payments, API/access instructions, public address roles, existing settlement examples for each requested mainnet, and integration/recovery documentation. The application has six required fields; an activity feed is optional for the later indexing step.

Base, Solana, BNB Chain, Arc and other networks can be proposed. Keep supported mainnets separate from testnet or planned support. Official X account unavailable? State **None**. No payment or repository fork is needed to apply. Existing applications remain valid: update their original thread.

## Maintainer review queue

Need a fresh total? Run `python3 scripts/count_listing_queue.py`. The [read-only queue counter](docs/QUEUE-COUNTER.md) checks every configured repository and result page, separates PRs/issues and applies explicit duplicate/already-listed policy. Counts do not decide readiness. No recurring task is installed.

[30 December 2026 follow-up index](reviews/2026-12-30-follow-ups.md) — 98 application groups contacted, with direct links to the posted checklists. New applicant replies must be reviewed separately; this index does not approve or publish a listing.

See the [dated listing review queue](REVIEW_QUEUE.md) for open registry proposals, recent submissions and review follow-up guidance. The snapshot does not approve or publish a listing.

## What happens after review?

Proposal → checks and any corrections → approval → integration and publication.

These are manual steps. Merging a proposal does not automatically deploy the website, start an indexer or verify every historical transaction. Approval is not a security audit, endorsement or a guarantee of listing or review time. Paid promotion does not replace listing review.

## Updates and safety

For corrections, update your open proposal or submit a new PR referencing the existing listing. Keep public facts and source links current. Never invent transaction counts or user numbers.

Keep credentials and private details out of GitHub. Do not publish passwords, API keys, private keys, signed payment authorizations or private contact details. The website’s private contact email and submission access key do not belong in a proposal.

[Browse proposals](https://github.com/X402blockchains/x402-registry/pulls) · [Ask a question](https://github.com/X402blockchains/x402-registry/issues) · [Explorer source](https://github.com/X402blockchains/x402blockchain)


## Confirming publication and activity

After approval, keep three separate checks in the listing record:

| Check | Evidence to record |
|---|---|
| Review complete | Approval comment or merged proposal, approved scope and review date |
| Website published | Exact public profile URL, working logo, correct official links and publication check date |
| Activity connected | Data source, network, tracked addresses, measurement window and last successful refresh |
| [Base Intel x402 API](https://x402-evm-utils.cloud.run) | Project Name |

A merged proposal may still be awaiting website publication. If your approved project is missing, reply on the original proposal with the expected project name, approval link and website page checked. Do not open duplicate applications.

For activity corrections, include the affected profile URL, exact UTC period, chain and sampled transaction hashes. Distinguish facilitator settlement transactions from merchant receipts and general wallet transfers. State whether volume covers USDC only or other assets, and separate incoming payments from outgoing transfers. Different measurement scopes must not be combined without explanation.

When a feed is unavailable or stale, preserve its last successful refresh time and describe the limitation. Missing data is not evidence of zero activity.
