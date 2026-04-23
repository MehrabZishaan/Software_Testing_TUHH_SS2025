# -------------------------
# Test Suite: Video Object Logic Coverage Test (Part 4B)
# Author: Md Shohanur Rahman
# -------------------------

from __future__ import unicode_literals

import unittest
from youtube_dl.extractor.common import InfoExtractor
from xml.etree.ElementTree import Element, SubElement
from youtube_dl.extractor.anvato import AnvatoIE


# Student 1: Md Shohanur Rahman

class DummyIE(InfoExtractor):
    def _real_extract(self, url):
        pass


class TestCommon(unittest.TestCase):

    def test_parse_smil_formats_minimal(self):
        """Keep the original working test"""
        smil = Element("smil")
        head = SubElement(smil, "head")
        meta = SubElement(head, "meta")
        meta.set("base", "http://test.base/")

        dummy = AnvatoIE()
        result = dummy._parse_smil_formats(smil, "http://example.com/smil.smil", "test_id")
        assert isinstance(result, list)

    def test_extract_video_object_basic(self):
        """Test basic VideoObject - covers main function"""
        dummy = DummyIE()
        
        html = '''
        <script type="application/ld+json">
        {
            "@context": "http://schema.org",
            "@type": "VideoObject",
            "name": "Test Video Title",
            "contentUrl": "http://example.com/video.mp4",
            "description": "Test video description"
        }
        </script>
        '''
        
        result = dummy._search_json_ld(html, 'test-video-id')
        self.assertIsInstance(result, dict)
        self.assertEqual(result.get('title'), 'Test Video Title')

    def test_tv_episode_basic(self):
        """Test TVEpisode branch - covers first main nested condition"""
        dummy = DummyIE()
        
        html = '''
        <script type="application/ld+json">
        {
            "@context": "http://schema.org",
            "@type": "TVEpisode",
            "name": "Episode 1",
            "episodeNumber": 1
        }
        </script>
        '''
        
        result = dummy._search_json_ld(html, 'test-episode-id')
        self.assertEqual(result.get('episode'), 'Episode 1')
        self.assertEqual(result.get('title'), 'Episode 1')  # Tests the nested if condition

    def test_tv_episode_with_season(self):
        """Test deeply nested condition - partOfSeason"""
        dummy = DummyIE()
        
        html = '''
        <script type="application/ld+json">
        {
            "@context": "http://schema.org",
            "@type": "TVEpisode",
            "name": "Episode 5",
            "partOfSeason": {
                "@type": "TVSeason",
                "name": "Season 2",
                "seasonNumber": 2
            }
        }
        </script>
        '''
        
        result = dummy._search_json_ld(html, 'test-episode-id')
        self.assertEqual(result.get('season'), 'Season 2')

    def test_movie_branch(self):
        """Test Movie elif branch"""
        dummy = DummyIE()
        
        html = '''
        <script type="application/ld+json">
        {
            "@context": "http://schema.org",
            "@type": "Movie",
            "name": "Test Movie"
        }
        </script>
        '''
        
        result = dummy._search_json_ld(html, 'test-movie-id')
        self.assertEqual(result.get('title'), 'Test Movie')

    def test_author_conditions(self):
        """Test the complex author conditional logic"""
        dummy = DummyIE()
        
        html = '''
        <script type="application/ld+json">
        {
            "@context": "http://schema.org",
            "@type": "VideoObject",
            "name": "Test Video",
            "author": {
                "@type": "Person",
                "name": "Test Author"
            }
        }
        </script>
        '''
        
        result = dummy._search_json_ld(html, 'test-video-id')
        self.assertEqual(result.get('uploader'), 'Test Author')


if __name__ == '__main__':
    unittest.main()