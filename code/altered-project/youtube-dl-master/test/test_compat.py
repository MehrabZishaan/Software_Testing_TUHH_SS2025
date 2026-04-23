# test/test_api_call_logic_task4_partc.py
import unittest
import json

from youtube_dl.extractor.fox import FOXIE
from youtube_dl.compat import compat_HTTPError
from youtube_dl.utils import ExtractorError


class DummyHTTPError(compat_HTTPError):
    """Stand-in for urllib.error.HTTPError that correctly implements repr."""
    def __init__(self, code, data):
        self.code = code
        self.msg = data.decode() if isinstance(data, bytes) else str(data)
        self._data = data if isinstance(data, bytes) else data.encode()

    def read(self):
        return self._data


class TestFoxIECallApiLogicCoverage(unittest.TestCase):
    def setUp(self):
        self.foxie = FOXIE()
        self.foxie._access_token = None  # Prevent real API logic

    def run_call_api(self, issues):
        """
        Stubs _download_json to throw ExtractorError(cause=DummyHTTPError(403,...))
        and stubs _parse_json to return our entitlementIssues.
        Returns the string of the raised ExtractorError.
        """
        payload = json.dumps({'entitlementIssues': issues}).encode()
        err = ExtractorError('oops', cause=DummyHTTPError(403, payload))

        # Stub methods to simulate failure and parsing
        self.foxie._download_json = lambda *args, **kwargs: (_ for _ in ()).throw(err)
        self.foxie._parse_json = lambda raw, vid, **kw: {'entitlementIssues': issues}

        with self.assertRaises(ExtractorError) as cm:
            self.foxie._call_api('any/path', 'vid123')

        return str(cm.exception)  # ✅ Use str(), not .msg

    # 1) Predicate Coverage: no entitlementIssues → just the original message
    def test_predicate_coverage_no_issues(self):
        msg = self.run_call_api([])
        self.assertIn('oops', msg)
        self.assertNotIn('cable service provider', msg)

    # 2) Active Clause Coverage: entitlementIssues contains errorCode 1005
    def test_active_clause_entitlement_1005(self):
        msg = self.run_call_api([{'errorCode': 1005, 'message': 'Auth failed'}])
        self.assertIn('only available via cable service provider', msg)

    # 3) Implicant Coverage: entitlementIssues without errorCode 1005
    def test_implicant_coverage_other_entitlement(self):
        msg = self.run_call_api([{'message': 'GeoBlocked'}])
        self.assertIn('GeoBlocked', msg)


if __name__ == '__main__':
    unittest.main()
