# test/test_api_call_logic_task4_partb.py

import unittest
from io import BytesIO
from unittest.mock import patch

from youtube_dl.compat import compat_HTTPError
from youtube_dl.utils import ExtractorError
from youtube_dl.extractor.fox import FOXIE


class TestFoxIECallApi(unittest.TestCase):
    def setUp(self):
        self.foxie = FOXIE()

    @patch.object(FOXIE, '_download_json')
    def test_call_api_basic(self, mock_download_json):
        # Basic 200 response
        mock_download_json.return_value = {'status': 'ok'}
        result = self.foxie._call_api('videos/test123', 'test123')
        self.assertEqual(result, {'status': 'ok'})
        mock_download_json.assert_called_once_with(
            'https://api2.fox.com/v2.0/videos/test123',
            'test123',
            data=None,
            headers={'X-Api-Key': self.foxie._API_KEY}
        )

    @patch.object(FOXIE, '_download_json')
    def test_call_api_with_token(self, mock_download_json):
        # If _access_token is set, Authorization header is added
        self.foxie._access_token = 'dummy_token'
        mock_download_json.return_value = {'status': 'ok'}
        _ = self.foxie._call_api('path', 'id')
        called_headers = mock_download_json.call_args[1]['headers']
        self.assertIn('Authorization', called_headers)
        self.assertEqual(called_headers['Authorization'], 'Bearer dummy_token')

    @patch.object(FOXIE, '_download_json')
    @patch.object(FOXIE, '_parse_json')
    def test_call_api_entitlement_issue(self, mock_parse_json, mock_download_json):
        # Simulate a 403 HTTPError with errorCode 1005 → cable-subscription message
        payload = '{"entitlementIssues":[{"errorCode":1005,"message":"Auth failed"}]}'
        http_err = compat_HTTPError(
            url=None, code=403, msg='Forbidden', hdrs=None,
            fp=BytesIO(payload.encode('utf-8'))
        )
        mock_download_json.side_effect = ExtractorError('orig', cause=http_err)
        mock_parse_json.return_value = {'entitlementIssues': [
            {'errorCode': 1005, 'message': 'Auth failed'}
        ]}
        with self.assertRaises(ExtractorError) as cm:
            self.foxie._call_api('videos/protected', 'protected_id')
        self.assertIn(
            'cable service provider',
            str(cm.exception),
            'Should raise the cable-subscription entitlement error'
        )

    @patch.object(FOXIE, '_download_json')
    @patch.object(FOXIE, '_parse_json')
    def test_call_api_other_entitlement(self, mock_parse_json, mock_download_json):
        # Simulate a 403 HTTPError with a non-1005 issue → raw message bubbled up
        payload = '{"entitlementIssues":[{"message":"GeoBlocked"}]}'
        http_err = compat_HTTPError(
            url=None, code=403, msg='Forbidden', hdrs=None,
            fp=BytesIO(payload.encode('utf-8'))
        )
        mock_download_json.side_effect = ExtractorError('orig', cause=http_err)
        mock_parse_json.return_value = {'entitlementIssues': [
            {'message': 'GeoBlocked'}
        ]}
        with self.assertRaises(ExtractorError) as cm:
            self.foxie._call_api('videos/geo', 'geo_id')
        self.assertIn(
            'GeoBlocked',
            str(cm.exception),
            'Should bubble up the raw entitlement message'
        )


if __name__ == '__main__':
    unittest.main()
