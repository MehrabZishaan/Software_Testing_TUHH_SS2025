from youtube_dl.utils import encodeFilename
from hypothesis import given, strategies as st

# Test 1: Ensure encodeFilename returns a string
@given(st.text())
def test_encode_returns_str(s):
    result = encodeFilename(s)
    assert isinstance(result, str), f"Expected string but got {type(result)}"

# Test 2: Ensure encodeFilename does not contain any surrogate characters
@given(st.text())
def test_encode_no_surrogate_characters(s):
    result = encodeFilename(s)
    # Surrogate characters are often invalid in file names, so check for their absence
    assert not any(0xDC80 <= ord(c) <= 0xDCFF for c in result), "Surrogate character found in encoded filename"

# Test 3: Ensure ASCII characters are preserved
@given(st.text(alphabet=st.characters(min_codepoint=32, max_codepoint=126)))
def test_encode_preserves_ascii(s):
    result = encodeFilename(s)
    # Check that all characters in the result are still within the ASCII range (0-127)
    assert all(ord(c) < 128 for c in result), f"Non-ASCII character found in encoded filename: {result}"

# Test 4: Test how encodeFilename handles an empty string
@given(st.text())
def test_encode_empty_string(s):
    result = encodeFilename("")
    # Expect the result to be an empty string
    assert result == "", f"Expected empty string but got {result}"