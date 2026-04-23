from hypothesis import given, strategies as st
from youtube_dl.utils import sanitize_filename

# 1. Alphanumeric + Short + Valid UTF-8
@given(st.text(alphabet="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789", min_size=1, max_size=10))
def test_alphanumeric_short_valid_utf8(s):
    result = sanitize_filename(s)
    assert isinstance(result, str)
    assert all(c.isalnum() or c in " .-_()" for c in result)

# 2. Whitespace + Long + Valid UTF-8
@given(st.text(alphabet=" \n\r\t", min_size=100, max_size=200))
def test_whitespace_long_valid_utf8(s):
    result = sanitize_filename(s)
    assert isinstance(result, str)
    assert '\n' not in result and '\r' not in result

# 3. Special Characters + Short + Valid UTF-8
@given(st.text(alphabet="!@#$%^&*()[]{}+=~`", min_size=1, max_size=10))
def test_special_chars_short_valid_utf8(s):
    result = sanitize_filename(s)
    assert isinstance(result, str)
    assert all(c not in "\n\r" for c in result)

# 4. Emoji + Short + Invalid UTF-8 (simulated by ignoring decoding errors)
@given(st.sampled_from(["🎵🎶🎸", "😊😂👍"]))
def test_emoji_short_invalid_utf8_sim(s):
    malformed = s.encode("utf-8").decode("utf-8", errors="ignore")
    result = sanitize_filename(malformed)
    assert isinstance(result, str)

# 5. Alphanumeric + Empty + Valid UTF-8
def test_alphanumeric_empty_valid_utf8():
    result = sanitize_filename("")
    assert isinstance(result, str)
    assert result == "_"  


# 6. Special Characters + Long + Invalid UTF-8 (simulated)
@given(st.text(alphabet="!@#$%^&*", min_size=100, max_size=200))
def test_special_chars_long_invalid_utf8_sim(s):
    malformed = s.encode("utf-8").decode("utf-8", errors="ignore")
    result = sanitize_filename(malformed)
    assert isinstance(result, str)
