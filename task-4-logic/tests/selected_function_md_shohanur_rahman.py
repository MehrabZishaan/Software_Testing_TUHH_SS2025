# -------------------------
# Test Suite 1: sanitize_filename
# Author: Md Shohanur Rahman
# -------------------------

# Function from group-06/code/altered-project/youtube-dl-master/youtube dl/extractor/common.py
def extract_video_object(e):
    """Extract video object data from JSON-LD element"""
    assert e['@type'] == 'VideoObject'
    author = e.get('author')
    info.update({
        'url': url_or_none(e.get('contentUrl')),
        'title': unescapeHTML(e.get('name')),
        'description': unescapeHTML(e.get('description')),
        'thumbnail': url_or_none(e.get('thumbnailUrl') or e.get('thumbnailURL')),
        'duration': parse_duration(e.get('duration')),
        'timestamp': unified_timestamp(e.get('uploadDate')),
        'uploader': author.get('name') if isinstance(author, dict) else author if isinstance(author, compat_str) else None,
        'filesize': float_or_none(e.get('contentSize')),
        'tbr': int_or_none(e.get('bitrate')),
        'width': int_or_none(e.get('width')),
        'height': int_or_none(e.get('height')),
        'view_count': int_or_none(e.get('interactionCount')),
    })
    extract_interaction_statistic(e)

    # This should be in a separate function (like _search_json_ld)
    for e in json_ld:
        if '@context' in e:
            item_type = e.get('@type')
            if expected_type is not None and expected_type != item_type:
                continue
            if item_type in ('TVEpisode', 'Episode'):
                episode_name = unescapeHTML(e.get('name'))
                info.update({
                    'episode': episode_name,
                    'episode_number': int_or_none(e.get('episodeNumber')),
                    'description': unescapeHTML(e.get('description')),
                })
                if not info.get('title') and episode_name:
                    info['title'] = episode_name
                part_of_season = e.get('partOfSeason')
                if isinstance(part_of_season, dict) and part_of_season.get('@type') in ('TVSeason', 'Season', 'CreativeWorkSeason'):
                    info.update({
                        'season': unescapeHTML(part_of_season.get('name')),
                        'season_number': int_or_none(part_of_season.get('seasonNumber')),
                    })
                part_of_series = e.get('partOfSeries') or e.get('partOfTVSeries')
                if isinstance(part_of_series, dict) and part_of_series.get('@type') in ('TVSeries', 'Series', 'CreativeWorkSeries'):
                    info['series'] = unescapeHTML(part_of_series.get('name'))
            elif item_type == 'Movie':
                info.update({
                    'title': unescapeHTML(e.get('name')),
                    'description': unescapeHTML(e.get('description')),
                    'duration': parse_duration(e.get('duration')),
                    'timestamp': unified_timestamp(e.get('dateCreated')),
                })
            elif item_type in ('Article', 'NewsArticle'):
                info.update({
                    'timestamp': parse_iso8601(e.get('datePublished')),
                    'title': unescapeHTML(e.get('headline')),
                    'description': unescapeHTML(e.get('articleBody')),
                })
            elif item_type == 'VideoObject':
                extract_video_object(e)  # This calls the function defined above
                if expected_type is None:
                    continue
                else:
                    break
            video = e.get('video')
            if isinstance(video, dict) and video.get('@type') == 'VideoObject':
                extract_video_object(video)
            if expected_type is None:
                continue
            else:
                break
    return dict((k, v) for k, v in info.items() if v is not None)