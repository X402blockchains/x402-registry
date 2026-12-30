import contextlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock
import urllib.error
import urllib.parse

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/count_listing_queue.py'
SPEC = importlib.util.spec_from_file_location('queue_counter', SCRIPT)
counter = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(counter)


def policy():
    return {'schema_version': 1, 'owner': 'example', 'repositories': ['registry', 'resources', 'empty'],
            'non_listing': {'registry/2': 'Maintenance'},
            'already_listed': {'registry/3': 'Published'},
            'related_applications': {'resources/1': 'registry/1'}}


class CountQueueTests(unittest.TestCase):
    def test_cross_repository_groups_keep_raw_counts_separate(self):
        snapshot = {'registry': [{'number': 1, 'state': 'open'}, {'number': 2, 'state': 'open'},
                                 {'number': 3, 'state': 'open'}, {'number': 4, 'state': 'closed'}],
                    'resources': [{'number': 1, 'state': 'open', 'pull_request': {}}], 'empty': []}
        result = counter.summarize(snapshot, policy())
        self.assertEqual(result['totals'], {'open_prs': 1, 'open_issues': 3, 'listing_records': 3,
                                          'unlisted_threads': 2, 'open_conversations': 4,
                                          'non_listing_records': 1, 'already_listed_records': 1,
                                          'application_groups': 1, 'related_duplicate_threads': 1})
        self.assertEqual(result['readiness'], 'not_assessed_by_counter')
        self.assertEqual(result['application_groups']['registry/1'], ['registry/1', 'resources/1'])
        self.assertEqual(result['repositories'][2]['repository'], 'empty')

    def test_reads_more_than_one_hundred_results(self):
        calls = []
        def getter(url, token):
            page = int(urllib.parse.parse_qs(urllib.parse.urlsplit(url).query)['page'][0])
            calls.append(page)
            numbers = range(1, 101) if page == 1 else [101]
            return [{'number': n, 'state': 'open'} for n in numbers]
        self.assertEqual(len(counter.fetch_repository('example', 'registry', getter)), 101)
        self.assertEqual(calls, [1, 2])

    def test_exact_full_page_reads_empty_following_page(self):
        calls = []
        def getter(url, token):
            page = int(urllib.parse.parse_qs(urllib.parse.urlsplit(url).query)['page'][0])
            calls.append(page)
            return [{'number': n, 'state': 'open'} for n in range(1, 101)] if page == 1 else []
        self.assertEqual(len(counter.fetch_repository('example', 'registry', getter)), 100)
        self.assertEqual(calls, [1, 2])

    def test_overlap_during_pagination_fails_instead_of_overcounting(self):
        def getter(url, token):
            page = urllib.parse.parse_qs(urllib.parse.urlsplit(url).query)['page'][0]
            return [{'number': n, 'state': 'open'} for n in range(1, 101)] if page == '1' else [{'number': 100}]
        with self.assertRaisesRegex(counter.QueueError, 'overlapping pages'):
            counter.fetch_repository('example', 'registry', getter)

    def test_api_error_object_is_not_an_empty_repository(self):
        with self.assertRaisesRegex(counter.QueueError, 'expected an issue list'):
            counter.fetch_repository('example', 'registry', lambda url, token: {'message': 'rate limited'})

    def test_missing_repository_snapshot_fails(self):
        with self.assertRaisesRegex(counter.QueueError, 'every configured repository'):
            counter.summarize({'registry': [], 'resources': []}, policy())

    def test_duplicate_snapshot_records_fail(self):
        snapshot = {'registry': [{'number': 1, 'state': 'open'}] * 2, 'resources': [], 'empty': []}
        with self.assertRaisesRegex(counter.QueueError, 'duplicate issue number'):
            counter.summarize(snapshot, policy())

    def test_unknown_issue_state_fails(self):
        with self.assertRaisesRegex(counter.QueueError, 'unknown issue state'):
            counter.summarize({'registry': [{'number': 1, 'state': 'unknown'}], 'resources': [], 'empty': []}, policy())

    def test_related_mapping_cycles_are_rejected(self):
        p = policy()
        p['related_applications']['registry/1'] = 'resources/1'
        with self.assertRaisesRegex(counter.QueueError, 'cycle'):
            counter.validate_policy(p)

    def test_overlapping_exclusion_categories_are_rejected(self):
        p = policy()
        p['already_listed']['registry/2'] = 'Also published'
        with self.assertRaisesRegex(counter.QueueError, 'two exclusion categories'):
            counter.validate_policy(p)

    def test_unknown_repository_in_policy_rule_is_rejected(self):
        p = policy()
        p['non_listing']['not-configured/1'] = 'Bad reference'
        with self.assertRaisesRegex(counter.QueueError, 'valid key'):
            counter.validate_policy(p)

    def test_noncanonical_issue_key_is_rejected(self):
        p = policy()
        p['non_listing']['registry/01'] = 'Would not match the real issue key'
        with self.assertRaisesRegex(counter.QueueError, 'valid key'):
            counter.validate_policy(p)

    def test_boolean_is_not_an_issue_number(self):
        snapshot = {'registry': [{'number': True, 'state': 'open'}], 'resources': [], 'empty': []}
        with self.assertRaisesRegex(counter.QueueError, 'invalid issue record'):
            counter.summarize(snapshot, policy())

    def test_closed_canonical_is_visible_as_a_warning(self):
        snapshot = {'registry': [], 'resources': [{'number': 1, 'state': 'open'}], 'empty': []}
        result = counter.summarize(snapshot, policy())
        self.assertEqual(result['totals']['application_groups'], 1)
        self.assertTrue(any('canonical thread is not open' in x for x in result['warnings']))

    def test_foreign_host_is_rejected_before_a_token_can_be_sent(self):
        with self.assertRaisesRegex(counter.QueueError, 'Only api.github.com'):
            counter.read_json('https://example.com/issues', token='dummy-test-token')

    def test_http_errors_do_not_print_authorization_or_response_bodies(self):
        opener = mock.Mock()
        opener.open.side_effect = urllib.error.HTTPError('https://api.github.com/', 403, 'denied', {}, None)
        with mock.patch.object(counter.urllib.request, 'build_opener', return_value=opener):
            with self.assertRaises(counter.QueueError) as caught:
                counter.read_json('https://api.github.com/repos/example/registry/issues', token='dummy-test-token')
        self.assertIn('HTTP 403', str(caught.exception))
        self.assertNotIn('dummy-test-token', str(caught.exception))

    def test_cli_failure_has_no_success_or_partial_output(self):
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory)
            (p/'policy.json').write_text(json.dumps(policy()))
            (p/'snapshot.json').write_text('{}')
            stdout, stderr = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                code = counter.main(['--policy', str(p/'policy.json'), '--snapshot', str(p/'snapshot.json')])
            self.assertEqual(code, 1)
            self.assertEqual(stdout.getvalue(), '')
            self.assertIn('Queue count failed', stderr.getvalue())


if __name__ == '__main__':
    unittest.main()
