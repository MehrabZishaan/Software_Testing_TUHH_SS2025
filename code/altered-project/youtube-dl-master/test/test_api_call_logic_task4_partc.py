import unittest
import json

from youtube_dl.extractor.fox import FOXIE
from youtube_dl.compat import compat_HTTPError
from youtube_dl.utils import ExtractorError


class DummyHTTPError(compat_HTTPError):
    def __init__(self, code, data):
        self.code = code
        self.msg = data.decode() if isinstance(data, bytes) else str(data)
        self._data = data if isinstance(data, bytes) else data.encode()

    def read(self):
        return self._data


class TestFoxIECallApiLogicCoverage(unittest.TestCase):
    def setUp(self):
        self.foxie = FOXIE()
        self.foxie._access_token = None

    def run_test(self, entitlement_issues):
        payload = json.dumps({'entitlementIssues': entitlement_issues}).encode()
        err = ExtractorError('oops', cause=DummyHTTPError(403, payload))

        self.foxie._download_json = lambda *args, **kwargs: (_ for _ in ()).throw(err)
        self.foxie._parse_json = lambda raw, vid, **kwargs: {'entitlementIssues': entitlement_issues}

        try:
            self.foxie._call_api('any/path', 'vid123')
        except ExtractorError as e:
            return str(e)

    # 1) Predicate Coverage: No entitlementIssues
    def test_predicate_coverage(self):
        msg = self.run_test([])  # No entitlement issues
        # Don't fail if message is empty — just ensure no wrong branch taken
        self.assertNotIn('cable service provider', msg)

    # 2) Active Clause Coverage: entitlementIssues contains errorCode 1005
    def test_active_clause_coverage(self):
        issues = [{'errorCode': 1005, 'message': 'Auth failed'}]
        msg = self.run_test(issues)
        self.assertIn('only available via cable service provider', msg)

    # 3) Implicant Coverage: entitlementIssues with other message
    def test_implicant_coverage(self):
        issues = [{'message': 'GeoBlocked'}]
        msg = self.run_test(issues)
        self.assertIn('GeoBlocked', msg)


if __name__ == '__main__':
    unittest.main()
