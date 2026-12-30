<p align="center"><img src="https://raw.githubusercontent.com/X402blockchains/x402blockchain/main/branding/github-header.svg" alt="X402blockchains" width="100%"></p>

# Count the listing queue correctly

The read-only queue counter covers every repository named in `reviews/queue-policy.json`. It uses Python's standard library and makes only public GitHub GET requests. It never posts comments, labels an application, merges a PR or deploys the website.

## Run it

From this repository:

```sh
python3 scripts/count_listing_queue.py
python3 scripts/count_listing_queue.py --format json > queue-snapshot.json
```

Python 3.8 or later is required. Public unauthenticated requests work within GitHub's rate limit. If necessary, provide a read-only `GITHUB_TOKEN` through your environment. Do not paste it into an application, a command argument, a policy file or the repository.

The counter follows every 100-record page for each configured repository. A GitHub API error, incomplete repository snapshot or overlapping pages causes the command to fail without printing a misleading partial total. If applications change during pagination, run it again.

No schedule or background task is installed. Run the counter when you need a fresh snapshot. A request follows no redirects, and an optional token is sent only to `api.github.com`.

## Know which number you are quoting

| Number | Meaning |
|---|---|
| Open conversations | Open issues plus open pull requests, counted once each |
| Listing-related records | Conversations after explicit maintenance/category exclusions |
| Unlisted threads | Listing-related records after known already-listed related records are removed |
| Application groups | Unlisted threads grouped through the explicit related-application map |

These numbers are not counts of individual products, customers, tokens, approved projects or ready listings. A batch application may describe several products. Readiness is always reported as `not_assessed_by_counter`.

## Maintain the classification policy

The policy records reviewed decisions rather than guessing from titles:

- `repositories`: every repository to include; add new application repositories here.
- `non_listing`: maintenance/category record keys and their reasons.
- `already_listed`: related records whose projects are already in the public catalog. Confirm the live profile before adding one.
- `related_applications`: a duplicate thread mapped to its canonical application, including across repositories.

Keys use `repository/number`. A record cannot be both maintenance and already listed. Related mappings must not cycle or target an excluded record. Policy keys that have since closed, or a related group whose canonical record is no longer open, produce warnings for maintainer review.

An open thread is not automatically rejected or approved. The policy does not change the original applications. Do not delete an applicant's evidence or combine payment activity across different products just because their applications are grouped.

## Saved snapshots and validation

For a reproducible offline check:

```sh
python3 scripts/count_listing_queue.py --snapshot path/to/snapshot.json --format json
python3 -m unittest discover -s tests -p 'test_count_listing_queue.py' -v
```

A saved snapshot is a JSON object whose keys are exactly the configured repository names. Each value is an array of issue records containing a positive integer `number`, an `open` or `closed` state and, for a PR, a `pull_request` field. Closed records are ignored. Keep snapshots public and minimal; do not include private applicant fields.

Tests cover pagination beyond 100 records, exact full pages, API errors, duplicate records, cross-repository grouping, stale policies, credential destination restrictions and failure without partial output.

When publishing a count, retain its UTC check time and the policy revision. Keep historical snapshots dated. Use the [review queue](../REVIEW_QUEUE.md) for decisions and the [completion guide](LISTING-COMPLETION.md) for applicant corrections.
