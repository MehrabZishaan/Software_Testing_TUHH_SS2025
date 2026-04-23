from hypothesis import given, strategies as st
from youtube_dl.utils import prepend_extension

SAFE_EXT = "mp4"

# 1. When filename ends with a dot, extension is inserted before the final dot
@given(s=st.text(min_size=1).filter(lambda x: not x.strip().endswith(f".{SAFE_EXT}")))
def test_appends_extension_when_missing(s):
    result = prepend_extension(s, SAFE_EXT)
    assert result.count(f".{SAFE_EXT}") == 1
    assert result.replace(f".{SAFE_EXT}", "") == s

# 2. No logic to avoid duplicating extension → test for append behavior, not deduplication
@given(base=st.text(min_size=1).filter(lambda x: f".{SAFE_EXT}" not in x))
def test_appends_even_if_extension_exists(base):
    filename = f"{base}.{SAFE_EXT}"
    result = prepend_extension(filename, SAFE_EXT)
    expected = f"{filename}.{SAFE_EXT}"
    assert result == expected

# 3. Extension with and without dot yields different results — test for actual behavior
@given(name=st.text(min_size=1).filter(lambda x: '.' not in x and x.strip() != ""))
def test_dot_vs_no_dot_ext_behavior(name):
    no_dot = prepend_extension(name, SAFE_EXT)
    with_dot = prepend_extension(name, f".{SAFE_EXT}")
    assert no_dot != with_dot
    assert no_dot.endswith(f".{SAFE_EXT}")
    assert with_dot.endswith(f"..{SAFE_EXT}")

# 4. Always returns a string (safe ext to avoid UnsafeExtensionError)
@given(
    s=st.text(),
    ext=st.sampled_from(["mp4", "avi", "mkv"])  # only allowed safe extensions
)
def test_return_type_is_string(s, ext):
    result = prepend_extension(s, ext)
    assert isinstance(result, str)