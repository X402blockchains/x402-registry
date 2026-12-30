#!/usr/bin/env python3
"""Count public listing conversations without deciding approval or publication."""
import argparse
import datetime
import json
import os
from pathlib import Path
import re
import sys
import urllib.error
import urllib.parse
import urllib.request


class QueueError(ValueError):
    pass


def validate_policy(policy):
    if policy.get('schema_version') != 1:
        raise QueueError('Unsupported queue policy schema')
    repos = policy.get('repositories', [])
    if not repos or len(repos) != len(set(repos)):
        raise QueueError('Repositories must be a non-empty unique list')
    if not all(re.fullmatch(r'[A-Za-z0-9_.-]+', r) for r in repos):
        raise QueueError('Invalid repository name')
    if not re.fullmatch(r'[A-Za-z0-9-]+', policy.get('owner', '')):
        raise QueueError('Invalid repository owner')

    def valid_key(key):
        try:
            repo, number = key.split('/')
            return repo in repos and re.fullmatch(r'[1-9][0-9]*', number) is not None
        except (AttributeError, ValueError):
            return False

    exclusions = set()
    for category in ('non_listing', 'already_listed'):
        entries = policy.get(category, {})
        if not isinstance(entries, dict):
            raise QueueError('Policy exclusions must be keyed objects')
        for key, reason in entries.items():
            if not valid_key(key) or not isinstance(reason, str) or not reason.strip():
                raise QueueError('Each exclusion needs a valid key and reason')
        if exclusions.intersection(entries):
            raise QueueError('An application cannot have two exclusion categories')
        exclusions.update(entries)
    aliases = policy.get('related_applications', {})
    if not isinstance(aliases, dict):
        raise QueueError('Related applications must be a keyed object')
    for key, canonical in aliases.items():
        if not valid_key(key) or not valid_key(canonical):
            raise QueueError('Invalid related-application key')
        if key in exclusions or canonical in exclusions:
            raise QueueError('Related applications cannot target excluded records')
        seen = set()
        current = key
        while current in aliases:
            if current in seen:
                raise QueueError('Related-application cycle')
            seen.add(current)
            current = aliases[current]
    return policy


def read_json(url, token=None):
    # Constructed URLs always use this one API host; never forward a token to links
    # found in an application or to a redirect destination.
    if urllib.parse.urlsplit(url).netloc != 'api.github.com':
        raise QueueError('Only api.github.com is accepted')
    headers = {'Accept': 'application/vnd.github+json',
               'User-Agent': 'X402blockchains-read-only-queue-counter'}
    if token:
        headers['Authorization'] = 'Bearer ' + token

    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, hdrs, newurl):
            return None

    try:
        request = urllib.request.Request(url, headers=headers, method='GET')
        with urllib.request.build_opener(NoRedirect()).open(request, timeout=30) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        raise QueueError(f'GitHub returned HTTP {error.code}; no partial totals produced') from None
    except (urllib.error.URLError, json.JSONDecodeError, TimeoutError):
        raise QueueError('GitHub could not be read; no partial totals produced') from None


def fetch_repository(owner, repo, getter=read_json, token=None):
    records = []
    seen = set()
    page = 1
    while True:
        query = urllib.parse.urlencode({'state': 'open', 'per_page': 100, 'page': page})
        data = getter(f'https://api.github.com/repos/{owner}/{repo}/issues?{query}', token)
        if not isinstance(data, list):
            raise QueueError(f'{repo}: expected an issue list, not an API error object')
        for item in data:
            if not isinstance(item, dict):
                raise QueueError(f'{repo}: invalid issue record')
            number = item.get('number')
            if type(number) is not int or number <= 0:
                raise QueueError(f'{repo}: invalid issue number')
            if number in seen:
                raise QueueError(f'{repo}: overlapping pages; retry after the queue settles')
            seen.add(number)
            records.append(item)
        if len(data) < 100:
            return records
        page += 1


def summarize(snapshot, policy):
    validate_policy(policy)
    if not isinstance(snapshot, dict) or set(snapshot) != set(policy['repositories']):
        raise QueueError('Snapshot must include every configured repository exactly once')
    non_listing = set(policy.get('non_listing', {}))
    already_listed = set(policy.get('already_listed', {}))
    aliases = policy.get('related_applications', {})
    rows = []
    groups = {}
    open_keys = set()
    for repo in policy['repositories']:
        row = {'repository': repo, 'open_prs': 0, 'open_issues': 0,
               'listing_records': 0, 'unlisted_threads': 0}
        if not isinstance(snapshot[repo], list):
            raise QueueError(f'{repo}: snapshot records must be a list')
        seen = set()
        for item in snapshot[repo]:
            if not isinstance(item, dict) or type(item.get('number')) is not int or item['number'] <= 0:
                raise QueueError(f'{repo}: invalid issue record')
            if item['number'] in seen:
                raise QueueError(f'{repo}: duplicate issue number in snapshot')
            seen.add(item['number'])
            if item.get('state') not in ('open', 'closed'):
                raise QueueError(f'{repo}: unknown issue state')
            if item['state'] != 'open':
                continue
            key = f"{repo}/{item['number']}"
            open_keys.add(key)
            row['open_prs' if 'pull_request' in item else 'open_issues'] += 1
            if key in non_listing:
                continue
            row['listing_records'] += 1
            if key in already_listed:
                continue
            row['unlisted_threads'] += 1
            canonical = key
            while canonical in aliases:
                canonical = aliases[canonical]
            groups.setdefault(canonical, []).append(key)
        rows.append(row)
    totals = {field: sum(row[field] for row in rows)
              for field in ('open_prs', 'open_issues', 'listing_records', 'unlisted_threads')}
    totals['open_conversations'] = totals['open_prs'] + totals['open_issues']
    totals['non_listing_records'] = totals['open_conversations'] - totals['listing_records']
    totals['already_listed_records'] = totals['listing_records'] - totals['unlisted_threads']
    totals['application_groups'] = len(groups)
    totals['related_duplicate_threads'] = totals['unlisted_threads'] - len(groups)
    warnings = []
    for canonical in groups:
        if canonical not in open_keys:
            warnings.append(f'{canonical}: canonical thread is not open; review the related mapping')
    absent = (non_listing | already_listed | set(aliases)) - open_keys
    if absent:
        warnings.append('Policy entries no longer open; review whether to archive them: ' + ', '.join(sorted(absent)))
    return {'schema_version': 1, 'owner': policy['owner'],
            'generated_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
            'readiness': 'not_assessed_by_counter', 'repositories': rows, 'totals': totals,
            'application_groups': {key: sorted(value) for key, value in sorted(groups.items())},
            'warnings': warnings}


def markdown(report):
    lines = ['# X402blockchains listing queue', '', 'Checked: ' + report['generated_at'], '',
             '| Repository | Open PRs | Open issues | Listing records | Unlisted threads |',
             '| --- | ---: | ---: | ---: | ---: |']
    for row in report['repositories']:
        lines.append('| {repository} | {open_prs} | {open_issues} | {listing_records} | {unlisted_threads} |'.format(**row))
    t = report['totals']
    lines += ['', f"Open conversations: {t['open_conversations']}. Listing-related records: {t['listing_records']}.",
              f"Unlisted application threads: {t['unlisted_threads']}; canonical application groups: {t['application_groups']}.",
              f"Excluded maintenance/category records: {t['non_listing_records']}; already-listed related records: {t['already_listed_records']}.",
              '', 'Application groups are not individual-product counts. This counter does not approve, merge, publish or assess readiness.']
    if report['warnings']:
        lines += ['', '## Policy checks', ''] + ['- ' + value for value in report['warnings']]
    return '\n'.join(lines) + '\n'


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--policy', type=Path, default=Path(__file__).resolve().parents[1] / 'reviews/queue-policy.json')
    parser.add_argument('--snapshot', type=Path, help='Read a saved repository-to-issues JSON snapshot instead of GitHub')
    parser.add_argument('--format', choices=('json', 'markdown'), default='markdown')
    args = parser.parse_args(argv)
    try:
        policy = validate_policy(json.loads(args.policy.read_text()))
        if args.snapshot:
            snapshot = json.loads(args.snapshot.read_text())
        else:
            snapshot = {repo: fetch_repository(policy['owner'], repo, token=os.environ.get('GITHUB_TOKEN'))
                        for repo in policy['repositories']}
        report = summarize(snapshot, policy)
    except (OSError, ValueError, TypeError) as error:
        print('Queue count failed: ' + str(error), file=sys.stderr)
        return 1
    print(json.dumps(report, indent=2) if args.format == 'json' else markdown(report), end='\n' if args.format == 'json' else '')
    return 0


if __name__ == '__main__':
    sys.exit(main())
