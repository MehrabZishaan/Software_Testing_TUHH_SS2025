# -------------------------
# Test Suite 4b: _real_extract logic testing from digg.py
# Author: Md Mehrabul Islam Zeshan
# -------------------------

import unittest
from unittest.mock import patch, MagicMock
from youtube_dl.extractor.common import InfoExtractor


class DummyExtractor(InfoExtractor):
    def _real_extract(self, url):
        display_id = self._match_id(url)
        webpage = self._download_webpage(url, display_id)

        info = self._parse_json(
            self._search_regex(
                r'(?s)video_info\s*=\s*({.+?});\n', webpage, 'video info',
                default='{}'), display_id, transform_source=lambda x: x,
            fatal=False)

        video_id = info.get('video_id')

        if video_id:
            provider = info.get('provider_name')
            if provider == 'youtube':
                return self.url_result(video_id, ie='Youtube', video_id=video_id)
            elif provider == 'jwplayer':
                return self.url_result('jwplatform:%s' % video_id, ie='JWPlatform', video_id=video_id)

        return self.url_result(url, 'Generic')


class TestRealExtractLogic(unittest.TestCase):

    @patch.object(DummyExtractor, '_match_id')
    @patch.object(DummyExtractor, '_download_webpage')
    @patch.object(DummyExtractor, '_search_regex')
    @patch.object(DummyExtractor, '_parse_json')
    @patch.object(DummyExtractor, 'url_result')
    def test_youtube_path(self, mock_url_result, mock_parse_json, mock_search_regex, mock_download_webpage, mock_match_id):
        """Covers: video_id is present + provider is youtube"""
        dummy = DummyExtractor()
        mock_match_id.return_value = "yt123"
        mock_download_webpage.return_value = "mock_webpage"
        mock_search_regex.return_value = '{"video_id": "abc123", "provider_name": "youtube"}'
        mock_parse_json.return_value = {"video_id": "abc123", "provider_name": "youtube"}
        dummy._real_extract("https://video.test")
        mock_url_result.assert_called_with("abc123", ie="Youtube", video_id="abc123")

    @patch.object(DummyExtractor, '_match_id')
    @patch.object(DummyExtractor, '_download_webpage')
    @patch.object(DummyExtractor, '_search_regex')
    @patch.object(DummyExtractor, '_parse_json')
    @patch.object(DummyExtractor, 'url_result')
    def test_jwplayer_path(self, mock_url_result, mock_parse_json, mock_search_regex, mock_download_webpage, mock_match_id):
        """Covers: video_id present + provider is jwplayer"""
        dummy = DummyExtractor()
        mock_match_id.return_value = "jw456"
        mock_download_webpage.return_value = "mock_webpage"
        mock_search_regex.return_value = '{"video_id": "def456", "provider_name": "jwplayer"}'
        mock_parse_json.return_value = {"video_id": "def456", "provider_name": "jwplayer"}
        dummy._real_extract("https://video.test")
        mock_url_result.assert_called_with("jwplatform:def456", ie="JWPlatform", video_id="def456")

    @patch.object(DummyExtractor, '_match_id')
    @patch.object(DummyExtractor, '_download_webpage')
    @patch.object(DummyExtractor, '_search_regex')
    @patch.object(DummyExtractor, '_parse_json')
    @patch.object(DummyExtractor, 'url_result')
    def test_provider_not_matched(self, mock_url_result, mock_parse_json, mock_search_regex, mock_download_webpage, mock_match_id):
        """Covers: video_id present + unknown provider"""
        dummy = DummyExtractor()
        mock_match_id.return_value = "vid789"
        mock_download_webpage.return_value = "mock_webpage"
        mock_search_regex.return_value = '{"video_id": "ghi789", "provider_name": "vimeo"}'
        mock_parse_json.return_value = {"video_id": "ghi789", "provider_name": "vimeo"}
        dummy._real_extract("https://video.test")
        mock_url_result.assert_called_with("https://video.test", 'Generic')

    @patch.object(DummyExtractor, '_match_id')
    @patch.object(DummyExtractor, '_download_webpage')
    @patch.object(DummyExtractor, '_search_regex')
    @patch.object(DummyExtractor, '_parse_json')
    @patch.object(DummyExtractor, 'url_result')
    def test_no_video_id_in_info(self, mock_url_result, mock_parse_json, mock_search_regex, mock_download_webpage, mock_match_id):
        """Covers: info is present, but video_id is missing"""
        dummy = DummyExtractor()
        mock_match_id.return_value = "noid000"
        mock_download_webpage.return_value = "mock_webpage"
        mock_search_regex.return_value = '{"provider_name": "youtube"}'
        mock_parse_json.return_value = {"provider_name": "youtube"}
        dummy._real_extract("https://video.test")
        mock_url_result.assert_called_with("https://video.test", 'Generic')


if __name__ == "__main__":
    unittest.main()
