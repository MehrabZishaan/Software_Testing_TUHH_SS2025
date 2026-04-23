# -------------------------
# Test Suite 4C: _real_extract from digg.py
# Author: Md Mehrabul Islam Zeshan
# -------------------------

import unittest
import json
from youtube_dl.extractor.digg import DiggIE


class DummyDiggIE(DiggIE):
    def __init__(self):
        super().__init__()

    def _match_id(self, url):
        return "dummy_id"

    def _download_webpage(self, url, display_id):
        return self.test_webpage

    def _search_regex(self, pattern, string, name, default=None, transform_source=None, fatal=True, group=None):
        # Simulate real behavior: return the JSON string portion directly from self.test_webpage
        import re
        match = re.search(pattern, string, re.DOTALL)
        if not match:
            return default
        value = match.group(1) if not group else match.group(group)
        return value  # Must return raw string for js_to_json to parse correctly

    def url_result(self, url, ie=None, video_id=None):
        return {'url': url, 'ie': ie, 'video_id': video_id}


class TestRealExtractLogicCoverage(unittest.TestCase):
    def setUp(self):
        self.dummy = DummyDiggIE()

    def run_test(self, has_video_id, provider):
        # JSON string format as found in a real webpage's <script> block
        if has_video_id:
            video_info_json = json.dumps({
                "video_id": "vid123",
                "provider_name": provider
            })
        else:
            video_info_json = json.dumps({})

        # Set mock HTML containing `video_info = {...};`
        self.dummy.test_webpage = f"video_info = {video_info_json};\n"
        return self.dummy._real_extract("http://example.com/video")

    # 1. Predicate Coverage (PC)
    def test_predicate_coverage(self):
        result_true = self.run_test(True, "youtube")
        self.assertEqual(result_true['ie'], 'Youtube')

        result_false = self.run_test(False, None)
        self.assertEqual(result_false['ie'], 'Generic')

    # 2. Correlated Active Clause Coverage (CACC)
    def test_cacc_clause_coverage(self):
        result_youtube = self.run_test(True, "youtube")
        self.assertEqual(result_youtube['ie'], 'Youtube')

        result_jwplayer = self.run_test(True, "jwplayer")
        self.assertEqual(result_jwplayer['ie'], 'JWPlatform')

        result_unknown = self.run_test(True, "vimeo")
        self.assertEqual(result_unknown['ie'], 'Generic')

    # 3. Implicant Coverage (IC)
    def test_implicant_coverage(self):
        result_youtube = self.run_test(True, "youtube")
        self.assertEqual(result_youtube['ie'], 'Youtube')

        result_jwplayer = self.run_test(True, "jwplayer")
        self.assertEqual(result_jwplayer['ie'], 'JWPlatform')

        result_missing = self.run_test(False, None)
        self.assertEqual(result_missing['ie'], 'Generic')


if __name__ == '__main__':
    unittest.main()
