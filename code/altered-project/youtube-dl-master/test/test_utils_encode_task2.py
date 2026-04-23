from hypothesis import given, strategies as st
from youtube_dl.utils import encodeFilename

# T1: ASCII-only, printable, short, no emoji
@given(st.just("filename.txt"))
def test_ascii_printable_short_no_emoji(s):
    result = encodeFilename(s)
    assert isinstance(result, str)
    assert "filename" in result

# T2: Contains newlines/tabs – check only type (not removal)
@given(st.just("file\nname\t.txt"))
def test_special_chars(s):
    result = encodeFilename(s)
    assert isinstance(result, str)
    # Just check it returns a string, no assumption of sanitization

# T3: Unicode (non-ASCII) input
@given(st.just("fílënâmé_日本語.txt"))
def test_unicode_filename(s):
    result = encodeFilename(s)
    assert isinstance(result, str)

# T4: Surrogate character handling – expect valid string, no assumption of stripping
@given(st.just("\udc80\udcff"))
def test_surrogate_characters(s):
    result = encodeFilename(s)
    assert isinstance(result, str)

# T5: Contains emojis
@given(st.just("video🎥title.mp4"))
def test_emoji_input(s):
    result = encodeFilename(s)
    assert isinstance(result, str)

# T6: Empty string
@given(st.just(""))
def test_empty_input(s):
    result = encodeFilename(s)
    assert result == ""