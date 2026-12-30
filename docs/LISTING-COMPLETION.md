<p align="center"><img src="https://raw.githubusercontent.com/X402blockchains/x402blockchain/main/branding/github-header.svg" alt="X402blockchains" width="100%"></p>

# Finish your X402blockchains listing application

Use your existing application issue or pull request. Reply with the final public links and a short list of corrections. You do not need a new application, a new purchase or a new social-media account.

## Choose the scope you want reviewed

| Scope | What it means | What it does not establish |
|---|---|---|
| Developer/resource guide | A factual reference to a public tool, library, specification or documentation | A complete website profile, paid delivery or network indexing |
| Basic website profile | A project page with confirmed identity, branding, official links, support and accurately described network/product scope | Independently verified customers, revenue, service quality or transaction totals |
| Payment/activity verification | Review of existing, attributable settlements and the associated route/result evidence | A security audit, endorsement or guarantees about future payments |
| Facilitator listing | A separate review of the operator, supported payments, API/access, address roles, settlement evidence and recovery instructions | Approval merely because a merchant uses another facilitator |

For facilitator applications, follow [the six-field requirements](../FACILITATOR-LISTING.md). Keep proposed/testnet support separate from operating mainnets.

## Website-profile completion checklist

- **Identity:** final project name, concise description and the official HTTPS homepage or maintained project page.
- **Branding:** a canonical HTTPS logo that returns actual image content. A page returning HTML, an access-denied response or an unrelated third-party image cannot be used as the logo. If you want to use the project's GitHub avatar, explicitly authorize it.
- **Documentation:** a getting-started page or maintained documentation that matches the submitted product.
- **Ownership and support:** a public reference linking the applicant/operator to the product, plus an accessible public support route. Do not publish private contacts or credentials.
- **Networks and scope:** list the exact initial networks and product category. A client SDK, merchant API and facilitator are different roles. Data coverage is not necessarily the payment-settlement network.
- **Social link, if available:** add the official project/operator X account, or state None. An X account is optional.
- **Payment details, when applicable:** version/scheme, method and route, asset/decimals, recipient and actual facilitator. For a genuinely free developer tool, mark payment fields Not applicable.

If a reviewer asks about a field you already supplied, link to the final value rather than opening another application.

## Existing payment evidence

For a payment-verified scope, identify the network, transaction/explorer link, asset, amount, recipient and named API route. Where available, connect that settlement to a retained, redacted result or receipt. Explain recipient changes, historical routes and operator-funded tests.

An unpaid HTTP 402 demonstrates a payment offer, not completed settlement or successful service delivery. A transfer to a shared receiving wallet alone does not identify which product was purchased. Signed off-chain receipts and on-chain settlements are different evidence.

**Do not make a new payment solely to answer a listing review.** You can request basic resource inclusion and leave stronger payment/activity claims unverified.

## Correcting deployment or integration issues

- Use a stable public hostname with a valid certificate; do not ask reviewers to bypass TLS checks.
- Give a reproducible unsigned request and its expected response. GET, POST and authenticated routes may behave differently; a root-page 404 does not prove every API route is down.
- Keep current prices, route/tool counts, versions and supported chains consistent between the proposal, website, OpenAPI and discovery documents.
- If a PR has a merge conflict, resolve it and reply with the updated commit. A clean merge or passing automation does not itself approve the listing.
- Explain failed or uncertain settlement and lost-result recovery without requiring a second charge for the same purchase.

## Reply format

Copy the relevant headings into your existing thread:

```text
Requested scope:
Final project name and description:
Official homepage:
Canonical logo:
Documentation / getting started:
Public ownership reference:
Public support:
Networks:
Payment configuration, or Not applicable:
Official X account, or None:
Existing payment evidence, if requesting payment verification:
Items corrected and links to the changes:
Related application(s), if any:
```

Do not include passwords, API keys, recovery words, private keys, customer data or usable signed payment authorizations.

## After you reply

Maintainers review the corrections, record the supported scope, then handle approval and website publication separately. A merged proposal is not proof that the website is deployed. Publication should be confirmed with the exact public profile URL and working logo. Activity indexing is a later, separate check.

See the [application guide](../README.md), [facilitator requirements](../FACILITATOR-LISTING.md) and [public directory](https://x402blockchains.com/).
