import unittest
from xml.etree.ElementTree import Element, SubElement
from youtube_dl.extractor.anvato import AnvatoIE


# -------------------------
# Test Suite: Part C - Logic Coverage of _parse_smil_formats
# Author: Md Rezwan A Rownok
# -------------------------

class TestParseSmilFormatsLogicCoverage(unittest.TestCase):
    def setUp(self):
        self.dummy = AnvatoIE()

    # Helper
    def run_test(self, proto, streamer_prefix, transform=False):
        smil = Element("smil")
        body = SubElement(smil, "body")
        video = SubElement(body, "video")
        video.set("src", "test.flv")
        video.set("proto", proto)
        video.set("streamer", streamer_prefix + "://server/app")

        if transform:
            def mock_transform(s, p):
                return "TRANSFORMED_" + s, "TRANSFORMED_" + p
        else:
            mock_transform = None

        formats = self.dummy._parse_smil_formats(
            smil,
            "http://example.com/smil.smil",
            "video_id",
            transform_rtmp_url=mock_transform
        )
        return formats

    # Test 1: Predicate Coverage (PC)
    def test_predicate_coverage(self):
        formats_rtmp = self.run_test("rtmp", "http")
        self.assertGreater(len(formats_rtmp), 0)

        formats_http = self.run_test("http", "http")
        self.assertGreater(len(formats_http), 0)

    # Test 2: Active Clause Coverage (ACC)
    def test_active_clause_coverage(self):
        formats_with_transform = self.run_test("rtmp", "rtmp", transform=True)
        self.assertTrue(formats_with_transform[0]['url'].startswith("TRANSFORMED_"))

        formats_without_transform = self.run_test("rtmp", "rtmp", transform=False)
        self.assertFalse(formats_without_transform[0]['url'].startswith("TRANSFORMED_"))

    # Test 3: Combinatorial Coverage (CoC)
    def test_combinatorial_coverage(self):
        # Both proto and streamer are rtmp
        result = self.run_test("rtmp", "rtmp", False)
        self.assertEqual(result[0]['ext'], 'flv')

        # proto = rtmp, streamer != rtmp
        result = self.run_test("rtmp", "http", False)
        self.assertEqual(result[0]['ext'], 'flv')

        # proto != rtmp, streamer = rtmp
        result = self.run_test("http", "rtmp", False)
        self.assertEqual(result[0]['ext'], 'flv')

        # proto != rtmp, streamer != rtmp
        result = self.run_test("http", "http", False)
        self.assertGreater(len(result), 0)


if __name__ == '__main__':
    unittest.main()
