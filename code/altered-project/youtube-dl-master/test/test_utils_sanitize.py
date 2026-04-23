from hypothesis import given, strategies as st
from youtube_dl.utils import sanitize_filename

# ✅ Test 1: sanitize_filename always returns a string
@given(st.text())
def test_returns_string(s):
    result = sanitize_filename(s)
    assert isinstance(result, str)

# ✅ Test 2: the result is never None
@given(st.text())
def test_result_not_none(s):
    result = sanitize_filename(s)
    assert result is not None

# ✅ Test 3: output does not contain newline characters
@given(st.text())
def test_no_newline_in_result(s):
    result = sanitize_filename(s)
    assert '\n' not in result and '\r' not in result

# ✅ Test 4: for alphanumeric input, output is the same or nearly the same
@given(st.text(alphabet="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 "))
def test_alphanumeric_preserved(s):
    result = sanitize_filename(s)
    assert all(c.isalnum() or c == ' ' for c in s)
    assert all(c.isalnum() or c in " .-_" for c in result)
