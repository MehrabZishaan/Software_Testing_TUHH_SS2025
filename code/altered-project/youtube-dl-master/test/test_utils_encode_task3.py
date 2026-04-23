# -------------------------
# Test Suite 1: sanitize_filename
# Author: Md Shohanur Rahman
# -------------------------

from hypothesis import given, strategies as st
from youtube_dl.utils import encodeFilename
import sys
import pytest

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

# T7: for_subprocess=True, should return str or bytes depending on system
def test_string_input_subprocess_mode():
    inp = "valid_filename.txt"
    result = encodeFilename(inp, for_subprocess=True)
    assert isinstance(result, (str, bytes))

# T8: bytes input with for_subprocess=True, should return same bytes
def test_bytes_input_subprocess_mode():
    inp = b"raw_bytes_file.txt"
    result = encodeFilename(inp, for_subprocess=True)
    assert result == inp

# T9: non-ASCII input
def test_non_ascii_input_for_subprocess():
    inp = "fílëñâmë_日本語.txt"
    result = encodeFilename(inp, for_subprocess=True)
    assert isinstance(result, (str, bytes))

# T10: empty string for subprocess
def test_empty_string_subprocess():
    result = encodeFilename("", for_subprocess=True)
    assert result in ("", b"")
    
# T11: mock platform to win32
def test_platform_independent_normalization(monkeypatch):
    monkeypatch.setattr(sys, "platform", "win32")
    result = encodeFilename("valid\\windows\\path.txt")
    assert "\\" not in result

# T12: wrong input type
def test_invalid_input_type():
    with pytest.raises(TypeError):
        encodeFilename(12345)