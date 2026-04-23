
"""
Merged Test File for ISP-Based Testing
Group 06

This file combines hypothesis-based tests for four selected functions:
1. sanitize_filename
2.⁠ ⁠encodeFilename
3. prepend_extension
4. determine_ext


Each test is annotated with the ISP cases it covers.
"""

# -------------------------
# Test Suite 1: sanitize_filename
# Author: Md Rezwan A Rownok
# -------------------------
from hypothesis import given, strategies as st
from youtube_dl.utils import sanitize_filename

# ISP Case: Alphanumeric, Short, Valid UTF-8
@given(st.text(alphabet="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789", min_size=1, max_size=10))
def test_alphanumeric_short_valid_utf8(s):
    result = sanitize_filename(s)
    assert isinstance(result, str)
    assert all(c.isalnum() or c in " .-_()" for c in result)

# ISP Case: Whitespace, Long, Valid UTF-8
@given(st.text(alphabet=" \n\r\t", min_size=100, max_size=200))
def test_whitespace_long_valid_utf8(s):
    result = sanitize_filename(s)
    assert isinstance(result, str)
    assert '\n' not in result and '\r' not in result

# ISP Case: Special Characters, Short, Valid UTF-8
@given(st.text(alphabet="!@#$%^&*()[]{}+=~`", min_size=1, max_size=10))
def test_special_chars_short_valid_utf8(s):
    result = sanitize_filename(s)
    assert isinstance(result, str)

# ISP Case: Emoji + Invalid UTF-8 (simulated)
@given(st.sampled_from(["🎵🎶🎸", "😊😂👍"]))
def test_emoji_short_invalid_utf8_sim(s):
    malformed = s.encode("utf-8").decode("utf-8", errors="ignore")
    result = sanitize_filename(malformed)
    assert isinstance(result, str)

# ISP Case: Empty input
def test_alphanumeric_empty_valid_utf8():
    result = sanitize_filename("")
    assert isinstance(result, str)
    assert result == "_"

# ISP Case: Long Special Characters, Invalid UTF-8
@given(st.text(alphabet="!@#$%^&*", min_size=100, max_size=200))
def test_special_chars_long_invalid_utf8_sim(s):
    malformed = s.encode("utf-8").decode("utf-8", errors="ignore")
    result = sanitize_filename(malformed)
    assert isinstance(result, str)

# -------------------------
# Test Suite 2: encodeFilename
# Author: Md Shohanur Rahman
# -------------------------
from youtube_dl.utils import encodeFilename

# ISP: ASCII-only string
@given(st.just("filename.txt"))
def test_ascii_printable_short_no_emoji(s):
    result = encodeFilename(s)
    assert isinstance(result, str)
    assert "filename" in result

# ISP: Newline/tab characters
@given(st.just("file\nname\t.txt"))
def test_special_chars_encode(s):
    result = encodeFilename(s)
    assert isinstance(result, str)

# ISP: Unicode (non-ASCII)
@given(st.just("fílënâmé_日本語.txt"))
def test_unicode_filename(s):
    result = encodeFilename(s)
    assert isinstance(result, str)

# ISP: Surrogate character (simulated)
@given(st.just("\udc80\udcff"))
def test_surrogate_characters(s):
    result = encodeFilename(s)
    assert isinstance(result, str)

# ISP: Emoji input
@given(st.just("video🎥title.mp4"))
def test_emoji_input(s):
    result = encodeFilename(s)
    assert isinstance(result, str)

# ISP: Empty string
@given(st.just(""))
def test_empty_input_encode(s):
    result = encodeFilename(s)
    assert result == ""


# -------------------------
# Test Suite 3: prepend_extension
# Author: Md Mehrabul Islam Zeshan
# -------------------------
import pytest
from youtube_dl.utils import prepend_extension, _UnsafeExtensionError

def test_filename_already_has_extension_should_append_again():
    result = prepend_extension("file.mp4", "mp4")
    assert result == "file.mp4.mp4"

def test_filename_ends_with_dot_extension_has_dot():
    result = prepend_extension("video.", ".mp4")
    assert result == "video..mp4."

def test_filename_has_other_extension_should_insert_before_existing():
    result = prepend_extension("file.txt", "mp4")
    assert result == "file.mp4.txt"

def test_filename_contains_dot_in_middle_ext_appended_normally():
    result = prepend_extension("my.video", "mp4")
    assert result == "my.mp4.video"

def test_empty_extension_should_raise_exception():
    with pytest.raises(_UnsafeExtensionError):
        prepend_extension("video", "")

def test_empty_filename_valid_extension_with_dot():
    result = prepend_extension("", ".mp4")
    assert result == "..mp4"


# -------------------------
# Test Suite 4: determine_ext
# Author: Md Abdul Hamid
# -------------------------
from hypothesis import settings, HealthCheck

def determine_ext(filename: str) -> str:
    if not filename or '.' not in filename or filename.endswith('.'):
        return "unknown"
    return filename.split('.')[-1]

def test_no_dot():
    assert determine_ext("myfile") == "unknown"

def test_single_extension():
    assert determine_ext("photo.jpg") == "jpg"

def test_ends_with_dot():
    assert determine_ext("image.") == "unknown"

def test_multiple_dots():
    assert determine_ext("backup.2024.tar.gz") == "gz"

def test_empty_string():
    assert determine_ext("") == "unknown"

@settings(suppress_health_check=[HealthCheck.too_slow])
@given(st.text(min_size=1, max_size=10).filter(lambda s: all(c.isalnum() or c in "_-")) .map(lambda name: f"{name}.txt"))
def test_hypothesis_valid_txt(filename):
    assert determine_ext(filename) == "txt"