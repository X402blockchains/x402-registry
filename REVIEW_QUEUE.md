# Listing review queue

## Current queue snapshot — 1 January 2027

**Twelve distinct projects are approved and published** in [New Listings](https://x402blockchains.com/#new-reviewed-listings). The [publication record](approved/2027-01-01-reviewed-listings.json) includes the canonical profile URLs and review scope. Eight applicant PRs in awesome-x402 were merged with their original commit ancestry, and [registry PR #144](https://github.com/X402blockchains/x402-registry/pull/144) preserves the four issue-based proposals. Issues #143, #142, #141 and #114 are completed.

SOLQUANT-402 and Moni Watch Cloud share one PR. AgentNuma's general, resource and Solana applications are one project. Its existing Solana thread now refers to an already-published basic directory profile, not a newly pending project; stronger payment claims remain unverified.

| Repository | Open PRs | Open issues | Listing records | Unlisted threads |
| --- | ---: | ---: | ---: | ---: |
| x402-registry | 18 | 22 | 39 | 36 |
| x402blockchain | 0 | 3 | 1 | 0 |
| X402blockchains | 0 | 0 | 0 | 0 |
| awesome-x402 | 55 | 4 | 59 | 58 |
| x402-examples | 0 | 0 | 0 | 0 |
| arc-x402-registry | 0 | 2 | 2 | 0 |
| x402-solana-registry | 0 | 1 | 1 | 0 |
| **Total** | **73** | **32** | **102** | **94** |

The 105 open conversations contain three non-listing discussions and eight already-listed related records. The remaining **94 unlisted threads group into 87 canonical application groups**. Some groups contain several products. These counts do not decide readiness.

TALA by Lille and Master AI Labs still need merge-conflict resolution. Project Opbou needs its proposed price range reconciled with the current catalog. These three are outside the newly published batch. Existing scopes, historical approvals and payment/activity limitations remain in force.

---

## Prior queue snapshot — 30 December 2026 (after approvals)

Seven listing PRs have been approved and merged under X402blockchains for **six distinct projects**: Manteclaw, Baywick, x402 Weather Agent, BaseSlip, Base Rug-Check and SlipHaul. Baywick has one related PR in each repository and is counted once as a project.

The [verified approval and merge record](approved/2026-12-30-reviewed-listings.json) contains the approved scopes, logos, official links, reviewed heads, review authors and merge SHAs. **Website publication is still pending for this batch.** The free BaseSlip developer tool is separate from the previously published BaseSlip Payment Replay Cases API.

| Repository | Open PRs | Open issues | Listing records | Unlisted open threads |
|---|---:|---:|---:|---:|
| x402-registry | 17 | 23 | 39 | 36 |
| awesome-x402 | 59 | 4 | 63 | 62 |
| x402blockchain | 0 | 3 | 1 | 0 |
| arc-x402-registry | 0 | 2 | 2 | 0 |
| x402-solana-registry | 0 | 0 | 0 | 0 |
| X402blockchains | 0 | 0 | 0 | 0 |
| x402-examples | 0 | 0 | 0 | 0 |
| **Total** | **76** | **32** | **105** | **98** |

The live read-only counter returned **108 open conversations**, including three non-listing discussions and seven already-listed related records. The **98 unlisted open threads group into 92 application groups** after six related duplicates are accounted for. These open-thread totals exclude the six newly approved projects whose PRs are now closed; those six remain in the separate website-publication queue. Some application groups contain multiple products.

The closed Baywick duplicate mapping is retired from the active counter policy; its relationship is preserved in the approval/follow-up records. No readiness, buyer, transaction or volume figure is inferred from these counts.

### Specific unresolved corrections

- **Agent Services:** the issue quotes product_csv_compare at 0.08 USDC, while the current catalog, service page and manifest say 0.01 USDC. The operator was asked to align the application before approval.
- **KasGate:** clarify platform-fee calculation and fee-recipient/gateway roles across offered payment schemes.
- **TALA:** the latest head 98f01699d11995d33aefe97b3e5bc36bff03ed3d accidentally removes the full listing and leaves only an affiliation fragment. Changes were requested, with a complete corrected entry supplied in the PR; restore the entry before approval.

No paid call or wallet action was performed. Manual metadata/documentation review was used; the merged PRs had no configured automated status/check runs. Approval and merging do not deploy the website or certify security, paid delivery or customer activity.

## Earlier queue snapshot — 30 December 2026 (before approvals)

This snapshot covers all seven public repositories. These are open conversations, not distinct-project or approval counts. The earlier snapshots are preserved below as history.

| Repository | Open pull requests | Open issues | Open listing-related records |
| --- | ---: | ---: | ---: |
| [awesome-x402](https://github.com/X402blockchains/awesome-x402/pulls) | 63 | 4 | 67 |
| [x402-registry](https://github.com/X402blockchains/x402-registry/pulls) | 20 | 23 | 42 |
| [x402blockchain](https://github.com/X402blockchains/x402blockchain/issues) | 0 | 3 | 1 |
| [arc-x402-registry](https://github.com/X402blockchains/arc-x402-registry/issues) | 0 | 2 | 2 |
| [x402-solana-registry](https://github.com/X402blockchains/x402-solana-registry) | 0 | 0 | 0 |
| [X402blockchains](https://github.com/X402blockchains/X402blockchains) | 0 | 0 | 0 |
| [x402-examples](https://github.com/X402blockchains/x402-examples) | 0 | 0 | 0 |
| **Total** | **83** | **32** | **112** |

Of 115 open conversations, three are maintenance/category discussions rather than listing applications. Seven listing-related records concern projects already in the public catalog. Grouping the remaining seven duplicate threads leaves **98 unlisted application groups across 105 threads**. Some groups contain several products; do not call this a count of individual tokens or products.

### Follow-ups and new replies

All 98 canonical groups received a project-specific completion request on 30 December. The [verified follow-up index](reviews/2026-12-30-follow-ups.md) links every posted comment. See the [completion guide](docs/LISTING-COMPLETION.md) for the final profile fields and reply format.

Six applicants replied during/after the batch: Manteclaw, Baywick, Weather Agent, BaseSlip, KasGate and TALA. These replies supply corrections for review; a reply does not itself approve, merge or publish a listing. Check the latest conversation before repeating an earlier missing-item request.

The [six-applicant correction recheck](reviews/2026-12-30-correction-rechecks.md) records verified image/documentation corrections, four sets of answered metadata questions and the remaining KasGate fee-description and TALA proposal-link fixes. These are review observations, not publication decisions.

BaseSlip Payment Replay Cases, Span Atlas and Paperquote Studio were published on 29 December and are completed records. The free BaseSlip receipt-checking developer tool is a separate application from BaseSlip Payment Replay Cases.

### Counting and decisions

- Keep raw GitHub records, canonical application groups and individually listed products separate.
- Exclude maintenance issues and already-listed related records before reporting the unlisted queue.
- For basic resource inclusion, do not require a new purchase, customer-volume claim or creation of an X account.
- A working image must return image content. A reachable documentation page, HTTP 402 challenge or clean merge alone does not prove a complete website profile, successful paid delivery or facilitator settlement.
- Link the final approval, publication URL and activity source separately. Preserve dated historical observations and update them when applicants supply corrections.

## Historical snapshot — 29 November 2026

Checked in Asia/Kuala_Lumpur. This is a count of open GitHub conversations, not an approval count or a list of distinct projects. Website-only applications are excluded.

| Repository | Open pull requests | Open issues |
| --- | ---: | ---: |
| [x402-registry](https://github.com/X402blockchains/x402-registry/pulls) | 30 | 5 |
| [awesome-x402](https://github.com/X402blockchains/awesome-x402/pulls) | 16 | 3 |
| [x402blockchain](https://github.com/X402blockchains/x402blockchain/pulls) | 0 | 2 |
| [x402-solana-registry](https://github.com/X402blockchains/x402-solana-registry/pulls) | 0 | 0 |
| Total | 46 | 10 |

There are 56 open conversations. GitHub's issues API includes pull requests, which were separated before counting. Open proposals can already hold a scoped approval or request corrections; do not interpret all 46 open PRs as unapproved projects.

### New conversations created 27–29 November (Malaysia time)

These six PRs describe five project names; TaxRail applied to two repositories. The dates below are creation dates, not later edits.

| Created (Malaysia) | Application |
| --- | --- |
| 2026-11-29 | [awesome-x402#28: Add a paid-services section (johnny5 x402, disclosed)](https://github.com/X402blockchains/awesome-x402/pull/28) |
| 2026-11-28 | [x402-registry#56: Add x402-Services — Skill Safety Inspector + Steem-Hive Market Desk (live 402-verified Solana USDC APIs)](https://github.com/X402blockchains/x402-registry/pull/56) |
| 2026-11-27 | [awesome-x402#27: Add NovaCraft x402 API (Base USDC REST + Streamable HTTP MCP)](https://github.com/X402blockchains/awesome-x402/pull/27) |
| 2026-11-27 | [awesome-x402#26: Add TaxRail to Developer tools](https://github.com/X402blockchains/awesome-x402/pull/26) |
| 2026-11-27 | [x402-registry#55: List TaxRail (proposals/taxrail.md)](https://github.com/X402blockchains/x402-registry/pull/55) |
| 2026-11-27 | [awesome-x402#25: Add FMF Tools to the ecosystem list](https://github.com/X402blockchains/awesome-x402/pull/25) |

Review the actual proposal and subsequent replies before deciding readiness. This snapshot does not approve, merge or publish any project. Memory01 now has a newer [proposal #54](https://github.com/X402blockchains/x402-registry/pull/54); review its relationship to the older #38 before counting it separately. Horizon Pulse's current [#37](https://github.com/X402blockchains/x402-registry/pull/37) title reports 88 paid HTTP resources; the historical 84-resource wording below is retained as a dated record, not a current verified count.

## Historical snapshot — 26 November 2026

The following records preserve the earlier queue, decisions and follow-ups. Their counts describe that date only. Use the current snapshot above for open-conversation totals.

Snapshot: 26 November 2026 (Asia/Kuala_Lumpur), after the merges and applicant follow-ups below. This is a dated index of public GitHub submissions, not a live dashboard or a website-publication list. Use each linked conversation for current evidence, requested changes and decisions. Website-only applications are outside this count.

## Open submissions

| Repository | Open pull requests | Open issues |
| --- | ---: | ---: |
| [x402-registry](https://github.com/X402blockchains/x402-registry) | 26 | 5 |
| [awesome-x402](https://github.com/X402blockchains/awesome-x402) | 12 | 3 |
| [x402blockchain](https://github.com/X402blockchains/x402blockchain) | 0 | 2 |

The 48 open conversations comprise 38 pull requests and 10 issues. These are not 48 distinct new applicants: some are duplicates, updates to approved projects, data corrections or policy discussions. The previous 25 November snapshot recorded 47 conversations; new submissions and subsequent merges changed the queue.

There are 37 canonical pending-project applications in the follow-up table below. Nettrux's existing general-directory approval, Horizon Pulse's metadata update and Vextorium's separate website request must not be counted as new unapproved projects. Manteclaw's Base and Solana proposals are treated as one project with separate network scopes.

## Completed merges, 26 November 2026

| Project | Pull request | Recorded scope |
| --- | --- | --- |
| Agent Payment Node | [awesome-x402#8](https://github.com/X402blockchains/awesome-x402/pull/8) | Newly approved developer-tool reference: local CLI/stdio MCP, owner-policy boundaries, macOS Apple Silicon and Node 24. Not a hosted-service or security certification. |
| x402 Compliance Utilities | [x402-registry#17](https://github.com/X402blockchains/x402-registry/pull/17) | Existing paid-API approval on Base and Solana. EUDR preflight is a structural data check, not a compliance determination. |
| 402Mob | [x402-registry#30](https://github.com/X402blockchains/x402-registry/pull/30) | Existing approval for the Base invoice-evidence endpoint only, with historical operator-test evidence. Other catalogue/wallet/escrow features are excluded. |
| Quantum Shield | [x402-registry#34](https://github.com/X402blockchains/x402-registry/pull/34) | Existing general app/resource-directory approval. Paid delivery, facilitator relationships and activity remain unverified and have a separate follow-up. |

A merged proposal does not automatically deploy the website, activate indexing, certify historical usage or expand a project's approved scope.

## Approved entries and updates awaiting correction

- Nettrux: [registry#35](https://github.com/X402blockchains/x402-registry/pull/35) and [awesome#16](https://github.com/X402blockchains/awesome-x402/pull/16) retain general project/reference approval. Both remain unmerged while the applicant replaces the unverified “first 3PL” claim with the approved factual freight-logistics description and preserves the statement that public x402 pay-and-book is not enabled. The applicant was asked to make the edits; contributor branches were not changed.
- Horizon Pulse: [registry#37](https://github.com/X402blockchains/x402-registry/pull/37) is a catalogue/count/contact update to an existing approval. The applicant's latest 84-paid-resource/75-MCP-tool report needs dated catalogue links and explicit count definitions. Preserve existing Base/Solana HTTP and Base-only MCP scope.
- Vextorium: [website issue#7](https://github.com/X402blockchains/x402blockchain/issues/7) is separate from its existing registry approval. Confirm website publication separately.
- Quantum Shield paid integration: [follow-up on merged #34](https://github.com/X402blockchains/x402-registry/pull/34#issuecomment-7184866062) requests a retained challenge, payment-to-delivered-report correlation, consistent facilitator identification and buyer recovery details. General directory inclusion must not be presented as paid-integration verification.

## Applicant follow-ups, 26 November 2026

Each of the following 37 canonical applications received a project-specific comment. Previously supplied valid evidence was acknowledged; applicants were not asked to repeat a payment. Read the linked comment and any later applicant reply before deciding whether evidence remains missing.

| Project | Canonical application and follow-up |
| --- | --- |
| Crypto DeFi Analytics | [x402-registry#49](https://github.com/X402blockchains/x402-registry/issues/49#issuecomment-7184855458) |
| M2MCent | [x402-registry#51](https://github.com/X402blockchains/x402-registry/pull/51#issuecomment-7184870897) |
| x402-contract-scan | [x402-registry#50](https://github.com/X402blockchains/x402-registry/pull/50#issuecomment-7184872287) |
| Manteclaw | [x402-registry#47](https://github.com/X402blockchains/x402-registry/pull/47#issuecomment-7184873962) |
| Chain Hunter | [x402-registry#46](https://github.com/X402blockchains/x402-registry/pull/46#issuecomment-7184875541) |
| AutoTasker Hub | [x402-registry#45](https://github.com/X402blockchains/x402-registry/pull/45#issuecomment-7184876753) |
| Pyfile | [x402-registry#44](https://github.com/X402blockchains/x402-registry/pull/44#issuecomment-7184877958) |
| AIPayGen | [x402-registry#43](https://github.com/X402blockchains/x402-registry/pull/43#issuecomment-7184879292) |
| Trading Signals Toolkit | [x402-registry#42](https://github.com/X402blockchains/x402-registry/pull/42#issuecomment-7184884363) |
| Orivale Agent Intelligence | [x402-registry#41](https://github.com/X402blockchains/x402-registry/pull/41#issuecomment-7184885651) |
| Moonbeam paid calls | [x402-registry#40](https://github.com/X402blockchains/x402-registry/pull/40#issuecomment-7184886773) |
| Taifoon | [x402-registry#39](https://github.com/X402blockchains/x402-registry/pull/39#issuecomment-7184888103) |
| Memory01 | [x402-registry#38](https://github.com/X402blockchains/x402-registry/pull/38#issuecomment-7184889182) |
| AuthiChain Signal | [x402-registry#36](https://github.com/X402blockchains/x402-registry/pull/36#issuecomment-7184890402) |
| FLINTTECH | [x402-registry#32](https://github.com/X402blockchains/x402-registry/pull/32#issuecomment-7184891690) |
| AgentKit Data | [x402-registry#31](https://github.com/X402blockchains/x402-registry/pull/31#issuecomment-7184897373) |
| Kronos BTC Price Forecast | [x402-registry#28](https://github.com/X402blockchains/x402-registry/pull/28#issuecomment-7184898765) |
| Pharos Atlas | [x402-registry#27](https://github.com/X402blockchains/x402-registry/pull/27#issuecomment-7184904822) |
| Painkiller | [x402-registry#26](https://github.com/X402blockchains/x402-registry/pull/26#issuecomment-7184906998) |
| Astra market data | [x402-registry#21](https://github.com/X402blockchains/x402-registry/pull/21#issuecomment-7184908212) |
| Grey Ridge Signals | [x402-registry#19](https://github.com/X402blockchains/x402-registry/pull/19#issuecomment-7184910305) |
| YRUZ | [x402-registry#18](https://github.com/X402blockchains/x402-registry/pull/18#issuecomment-7184911708) |
| Machina | [x402-registry#15](https://github.com/X402blockchains/x402-registry/pull/15#issuecomment-7184918562) |
| Automaton Sovereign | [x402-registry#5](https://github.com/X402blockchains/x402-registry/pull/5#issuecomment-7184920459) |
| VerifyPulse | [x402-registry#4](https://github.com/X402blockchains/x402-registry/issues/4#issuecomment-7184921821) |
| Solana Data API | [x402-registry#2](https://github.com/X402blockchains/x402-registry/issues/2#issuecomment-7184923200) |
| bilbop | [x402-registry#1](https://github.com/X402blockchains/x402-registry/pull/1#issuecomment-7184924273) |
| Extract JSON | [awesome-x402#24](https://github.com/X402blockchains/awesome-x402/pull/24#issuecomment-7184925545) |
| Switch402 | [awesome-x402#23](https://github.com/X402blockchains/awesome-x402/pull/23#issuecomment-7184926833) |
| BaseGuard402 | [awesome-x402#22](https://github.com/X402blockchains/awesome-x402/pull/22#issuecomment-7184932616) |
| BRAINIAC.software | [awesome-x402#21](https://github.com/X402blockchains/awesome-x402/pull/21#issuecomment-7184934534) |
| Screwtape.ai | [awesome-x402#20](https://github.com/X402blockchains/awesome-x402/issues/20#issuecomment-7184935894) |
| x402 Launch Fix | [awesome-x402#14](https://github.com/X402blockchains/awesome-x402/pull/14#issuecomment-7184937440) |
| Cian Endpoint Audit | [awesome-x402#12](https://github.com/X402blockchains/awesome-x402/pull/12#issuecomment-7184938963) |
| Open Rails Data Agent | [awesome-x402#4](https://github.com/X402blockchains/awesome-x402/issues/4#issuecomment-7184940398) |
| FractalAI PQC Receipts | [awesome-x402#3](https://github.com/X402blockchains/awesome-x402/pull/3#issuecomment-7184941658) |
| Clarity | [awesome-x402#1](https://github.com/X402blockchains/awesome-x402/pull/1#issuecomment-7184943282) |

Additional correction/follow-up comments were posted for [Nettrux registry#35](https://github.com/X402blockchains/x402-registry/pull/35#issuecomment-7184863433), [Nettrux awesome#16](https://github.com/X402blockchains/awesome-x402/pull/16#issuecomment-7184864847), [Quantum Shield #34](https://github.com/X402blockchains/x402-registry/pull/34#issuecomment-7184866062) and [Horizon Pulse #37](https://github.com/X402blockchains/x402-registry/pull/37#issuecomment-7184867243): 41 posted follow-up comments in total. All comments were read back under X402blockchains after posting.

## Recent submissions, 25–26 November 2026

These are submission dates in Asia/Kuala_Lumpur, not dates of edits to older applications. Superseded x402-contract-scan PR #48 is excluded in favour of canonical #50.

| Created | Project | Application |
| --- | --- | --- |
| 2026-11-26 | Proposal: M2MCent (Base Mainnet x402 V2 API & Facilitator) | [x402-registry#51](https://github.com/X402blockchains/x402-registry/pull/51) |
| 2026-11-26 | Add x402-contract-scan (Base USDC pay-per-request risk scan API) | [x402-registry#50](https://github.com/X402blockchains/x402-registry/pull/50) |
| 2026-11-26 | Add Extract JSON | [awesome-x402#24](https://github.com/X402blockchains/awesome-x402/pull/24) |
| 2026-11-25 | [Listing] Crypto DeFi Analytics — x402 Base token analytics | [x402-registry#49](https://github.com/X402blockchains/x402-registry/issues/49) |
| 2026-11-25 | Add Switch402 to a new Live services section | [awesome-x402#23](https://github.com/X402blockchains/awesome-x402/pull/23) |

## Registry proposal queue

These are the 26 open registry proposal PRs at the snapshot. An open PR can have an existing scoped approval, requested corrections or no completed review; open state alone does not decide listing readiness.

| Proposal | Applicant |
| --- | --- |
| [#51: Proposal: M2MCent (Base Mainnet x402 V2 API & Facilitator)](https://github.com/X402blockchains/x402-registry/pull/51) | [Evozim](https://github.com/Evozim) |
| [#50: Add x402-contract-scan (Base USDC pay-per-request risk scan API)](https://github.com/X402blockchains/x402-registry/pull/50) | [quoze62](https://github.com/quoze62) |
| [#47: Add Manteclaw x402 APIs (Base + Solana)](https://github.com/X402blockchains/x402-registry/pull/47) | [manteclaw](https://github.com/manteclaw) |
| [#46: List chain-hunter-x402: 11 pay-per-call endpoints for AI agents (USDC on Base + Solana)](https://github.com/X402blockchains/x402-registry/pull/46) | [IVANLI2412](https://github.com/IVANLI2412) |
| [#45: List AutoTasker Hub — x402 China Social Data MCP (Base USDC)](https://github.com/X402blockchains/x402-registry/pull/45) | [breezesamuel](https://github.com/breezesamuel) |
| [#44: List Pyfile x402 API](https://github.com/X402blockchains/x402-registry/pull/44) | [pyfile-toolkit](https://github.com/pyfile-toolkit) |
| [#43: Add AIPayGen (API + remote MCP, Base)](https://github.com/X402blockchains/x402-registry/pull/43) | [Damien829](https://github.com/Damien829) |
| [#42: List Trading Signals Toolkit](https://github.com/X402blockchains/x402-registry/pull/42) | [gdietsch](https://github.com/gdietsch) |
| [#41: List Orivale Agent Intelligence](https://github.com/X402blockchains/x402-registry/pull/41) | [tapirro](https://github.com/tapirro) |
| [#40: List Moonbeam paid calls](https://github.com/X402blockchains/x402-registry/pull/40) | [yawningmonsoon](https://github.com/yawningmonsoon) |
| [#39: List Taifoon](https://github.com/X402blockchains/x402-registry/pull/39) | [yawningmonsoon](https://github.com/yawningmonsoon) |
| [#38: Add Memory01 proposal](https://github.com/X402blockchains/x402-registry/pull/38) | [geco](https://github.com/geco) |
| [#37: Update Horizon Pulse: 84 paid routes; drop private repository links](https://github.com/X402blockchains/x402-registry/pull/37) | [horizon-pulse](https://github.com/horizon-pulse) |
| [#36: List AuthiChain Signal](https://github.com/X402blockchains/x402-registry/pull/36) | [Z-kie](https://github.com/Z-kie) |
| [#35: List Nettrux](https://github.com/X402blockchains/x402-registry/pull/35) | [alexcarney460-hue](https://github.com/alexcarney460-hue) |
| [#32: Add FLINTTECH x402 proposal](https://github.com/X402blockchains/x402-registry/pull/32) | [bdickie9](https://github.com/bdickie9) |
| [#31: List AgentKit Data](https://github.com/X402blockchains/x402-registry/pull/31) | [halfabillion](https://github.com/halfabillion) |
| [#28: List My Agent: Kronos BTC Price Forecast](https://github.com/X402blockchains/x402-registry/pull/28) | [nexis-shop](https://github.com/nexis-shop) |
| [#27: List Pharos Atlas specialist-source network and reference APIs](https://github.com/X402blockchains/x402-registry/pull/27) | [summerallclayton-ops](https://github.com/summerallclayton-ops) |
| [#26: List Painkiller agent recovery API](https://github.com/X402blockchains/x402-registry/pull/26) | [gggggggg424242](https://github.com/gggggggg424242) |
| [#21: List Astra market data (x402)](https://github.com/X402blockchains/x402-registry/pull/21) | [astratc](https://github.com/astratc) |
| [#19: List Grey Ridge Signals x402 DeFi & market-data API](https://github.com/X402blockchains/x402-registry/pull/19) | [rezearcher](https://github.com/rezearcher) |
| [#18: Listing proposal: YRUZ (x402 v1/v2 APIs on Solana and Base)](https://github.com/X402blockchains/x402-registry/pull/18) | [xzntexe](https://github.com/xzntexe) |
| [#15: proposals: add Machina (paid REST API, Base mainnet)](https://github.com/X402blockchains/x402-registry/pull/15) | [NyTerry](https://github.com/NyTerry) |
| [#5: proposals: add Automaton Sovereign (paid API + agent, Base mainnet)](https://github.com/X402blockchains/x402-registry/pull/5) | [baianomarceloeduardo-jpg](https://github.com/baianomarceloeduardo-jpg) |
| [#1: Add bilbop x402 Solana sellers (api.bilbop.org)](https://github.com/X402blockchains/x402-registry/pull/1) | [bilbop1](https://github.com/bilbop1) |

## Review and follow-up

1. Read the proposal and existing review conversation. Link related issues and duplicate proposals so one project is not counted twice; preserve the applicant's original submission and evidence.
2. Check the official project reference, working public website and documentation, logo, category and networks. Do not infer project ownership from a wallet alone.
3. For a paid product, distinguish a seller API from a payment facilitator. Check the stated route and method, payment terms, network, asset and decimals against public documentation. Separate operator-test settlements from customer activity. Do not initiate paid calls as part of a listing review without a separately authorized payment workflow.
4. Record the evidence checked and any remaining question in the review. Distinguish requested changes, approval and merge. A proposal merge is not proof that a website listing or indexer has gone live.
5. Confirm publication separately against the live directory. Keep reported wallet activity, indexed settlement evidence, coverage and time windows distinct; missing activity data is not zero usage.

For applicant requirements, use the [listing guide](README.md) and [proposal template](.github/PULL_REQUEST_TEMPLATE.md). Do not publish credentials or private applicant details in a review.

## Refreshing this snapshot

Recount open issues and pull requests in each repository and check creation timestamps for the stated date window. GitHub's issues API includes pull requests: classify records with a `pull_request` field as PRs and count them only once. Retain the snapshot date and avoid presenting conversation totals as unique approved projects. No listing is approved, merged or published by updating this document.
