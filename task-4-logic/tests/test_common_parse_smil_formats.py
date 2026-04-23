# -------------------------
# Test Suite: SMIL & JSON-LD parsing logic tests (Part 4B)
# Author: Md Rezwan A Rownok
# -------------------------


#!/usr/bin/env python
# coding: utf-8
from __future__ import unicode_literals

import unittest
from unittest.mock import Mock, patch
from youtube_dl.extractor.common import InfoExtractor
from xml.etree.ElementTree import Element, SubElement


class MockDownloader:
    def to_screen(self, msg):
        pass
    
    def report_warning(self, msg):
        pass


class DummyIE(InfoExtractor):
    def __init__(self):
        super(DummyIE, self).__init__(MockDownloader())
    
    def _real_extract(self, url):
        pass


class TestCommon(unittest.TestCase):

    # ======= TEST 1: BASELINE (for question b) =======
    def test_extract_video_object_basic(self):
        """Basic VideoObject test - establishes baseline coverage"""
        dummy = DummyIE()
        
        html = '''
        <script type="application/ld+json">
        {
            "@context": "http://schema.org",
            "@type": "VideoObject",
            "name": "Test Video",
            "contentUrl": "http://example.com/video.mp4",
            "author": {
                "@type": "Person", 
                "name": "Test Author"
            }
        }
        </script>
        '''
        
        result = dummy._search_json_ld(html, 'test-video-id')
        self.assertIsInstance(result, dict)
        self.assertEqual(result.get('title'), 'Test Video')
        self.assertEqual(result.get('uploader'), 'Test Author')

    # ======= TEST 2: COMBINATORIAL COVERAGE (CoC) - TRUE case =======
    def test_rtmp_predicate_true(self):
        """CoC: Tests RTMP predicate when TRUE (proto=='rtmp' OR streamer.startswith('rtmp'))"""
        smil = Element("smil")
        body = SubElement(smil, "body")
        video = SubElement(body, "video")
        video.set("src", "test.flv")
        video.set("proto", "rtmp")  # First clause TRUE
        video.set("streamer", "http://server.com/app")  # Second clause FALSE

        dummy = DummyIE()
        result = dummy._parse_smil_formats(smil, "http://example.com/smil.smil", "test_id")
        
        # Should enter RTMP branch
        self.assertGreater(len(result), 0)
        self.assertEqual(result[0]['ext'], 'flv')
        self.assertTrue(result[0]['format_id'].startswith('rtmp-'))

    # ======= TEST 3: COMBINATORIAL COVERAGE (CoC) - FALSE case =======
    def test_rtmp_predicate_false(self):
        """CoC: Tests RTMP predicate when FALSE - uses local file path to avoid network"""
        smil = Element("smil")
        body = SubElement(smil, "body")
        video = SubElement(body, "video")
        video.set("src", "video.mp4")  # Local path, no HTTP
        video.set("proto", "http")  # First clause FALSE
        video.set("streamer", "http://server.com/app")  # Second clause FALSE
        video.set("system-bitrate", "1000000")

        dummy = DummyIE()
        result = dummy._parse_smil_formats(smil, "http://example.com/smil.smil", "test_id")
        
        # Should NOT enter RTMP branch, should process as regular format
        self.assertGreater(len(result), 0)
        # Will create a format but won't be HTTP since URL validation will fail
        self.assertIsInstance(result, list)

    # ======= TEST 4: ACTIVE CLAUSE COVERAGE (ACC) =======
    def test_rtmp_transform_determines_outcome(self):
        """ACC: Tests where transform_rtmp_url clause determines the outcome"""
        def mock_transform(streamer, src):
            return "TRANSFORMED_" + streamer, "TRANSFORMED_" + src

        smil = Element("smil")
        body = SubElement(smil, "body")
        video = SubElement(body, "video")
        video.set("src", "test.flv")
        video.set("proto", "rtmp")
        video.set("streamer", "rtmp://server.com/app")

        dummy = DummyIE()
        result = dummy._parse_smil_formats(smil, "http://example.com/smil.smil", "test_id", 
                                         transform_rtmp_url=mock_transform)
        
        # The transform_rtmp_url condition should determine the final URL values
        self.assertEqual(result[0]['url'], 'TRANSFORMED_rtmp://server.com/app')
        self.assertEqual(result[0]['play_path'], 'TRANSFORMED_test.flv')

    # ======= TEST 5: PREDICATE COVERAGE (PC) =======
    @patch('youtube_dl.extractor.common.InfoExtractor._extract_m3u8_formats')
    def test_alternative_branch_coverage(self, mock_m3u8):
        """PC: Tests M3U8 branch (alternative to RTMP branch)"""
        # Mock the M3U8 extraction to avoid network calls
        mock_m3u8.return_value = [{'url': 'http://example.com/stream.m3u8', 'ext': 'mp4'}]
        
        smil = Element("smil")
        body = SubElement(smil, "body")
        video = SubElement(body, "video")
        video.set("src", "playlist.m3u8")
        video.set("proto", "m3u8")

        dummy = DummyIE()
        result = dummy._parse_smil_formats(smil, "http://example.com/smil.smil", "test_id")
        
        # Should enter M3U8 branch instead of RTMP
        self.assertIsInstance(result, list)
        mock_m3u8.assert_called_once()  # Verify M3U8 extraction was called

    # ======= TEST 6: NESTED STRUCTURE COVERAGE =======
    def test_deeply_nested_tv_episode(self):
        """Tests deeply nested conditional: TVEpisode with partOfSeason"""
        dummy = DummyIE()
        
        html = '''
        <script type="application/ld+json">
        {
            "@context": "http://schema.org",
            "@type": "TVEpisode",
            "name": "Final Episode",
            "episodeNumber": 10,
            "partOfSeason": {
                "@type": "TVSeason",
                "name": "Season 2", 
                "seasonNumber": 2
            }
        }
        </script>
        '''
        
        result = dummy._search_json_ld(html, 'test-episode-id')
        
        # Tests nested condition: isinstance(part_of_season, dict) AND part_of_season.get('@type') in (...)
        self.assertEqual(result.get('episode'), 'Final Episode')
        self.assertEqual(result.get('season'), 'Season 2')
        self.assertEqual(result.get('season_number'), 2)


if __name__ == '__main__':
    unittest.main()