from hypothesis import given, strategies as st
from youtube_dl.utils import determine_ext


# 1. Returns string with no leading dot/space (case may vary)
@given(st.text())
def test_ext_clean(s):
    result = determine_ext('.' + s.strip())
    assert isinstance(result, str)
    if result != 'unknown_video':
        assert not result.startswith('.')
        assert ' ' not in result


# 2. Empty or dot-only input returns "unknown_video"
@given(st.text(alphabet=' .'))
def test_dot_only(s):
    result = determine_ext(s)
    assert result == 'unknown_video'


# 3. Strips spaces inside and around (result won't contain any space)
@given(st.text(), st.text())
def test_internal_spaces(a, b):
    raw = '. ' + a + ' . ' + b
    result = determine_ext(raw)
    assert ' ' not in result


# 4. Handles numeric extensions or falls back to "unknown_video"
@given(st.text(alphabet=st.characters(whitelist_categories=('Nd',)), min_size=1))
def test_numeric_ext(s):
    result = determine_ext(s)
    assert result.isdigit() or result == 'unknown_video'
