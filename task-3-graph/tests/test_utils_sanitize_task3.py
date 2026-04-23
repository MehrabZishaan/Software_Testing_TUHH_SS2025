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


def test_windows_reserved_device_name():
    result = sanitize_filename("CON.txt")
    assert result != "CON.txt", "sanitize_filename did not sanitize a reserved device name"
