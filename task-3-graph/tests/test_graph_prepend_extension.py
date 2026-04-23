import pytest
from youtube_dl.utils import prepend_extension, _UnsafeExtensionError

"""
Graph-Based Test Suite for `prepend_extension()`

Coverage Criteria:
- Edge Coverage (EC)
- Edge-Pair Coverage (EPC)

Member: Md Mehrabul Islam Zeshan
"""


# --- Test Case 1 ---
def test_filename_already_has_extension_should_append_again():
    """
    Case: filename ends with '.mp4', extension is 'mp4'
    Covers: q1=A1 (ends with ext), q2=A1 (no dot), q3=A1 (normal content), q4=B (non-empty)
    Expected: .mp4 is appended again
    """
    result = prepend_extension("file.mp4", "mp4")
    assert result == "file.mp4.mp4"


# --- Test Case 2 ---
def test_filename_ends_with_dot_extension_has_dot():
    """
    Case: filename ends with '.', extension is '.mp4'
    Covers: q1=A3 (no ext), q2=A2 (with dot), q3=A2 (ends with dot), q4=B (non-empty)
    Expected: Extra dot preserved, result ends with '.mp4.'
    """
    result = prepend_extension("video.", ".mp4")
    assert result == "video..mp4."


# --- Test Case 3 ---
def test_filename_has_other_extension_should_insert_before_existing():
    """
    Case: filename is 'file.txt', extension is 'mp4'
    Covers: q1=A2 (other ext), q2=A1 (no dot), q3=A1 (normal), q4=B (non-empty)
    Expected: ext is inserted before existing extension
    """
    result = prepend_extension("file.txt", "mp4")
    assert result == "file.mp4.txt"


# --- Test Case 4 ---
def test_filename_contains_dot_in_middle_ext_appended_normally():
    """
    Case: filename is 'my.video', extension is 'mp4'
    Covers: q1=A3 (no ext), q2=A1 (no dot), q3=A3 (dot in middle), q4=B (non-empty)
    Expected: ext is inserted before the last component
    """
    result = prepend_extension("my.video", "mp4")
    assert result == "my.mp4.video"


# --- Test Case 5 ---
def test_empty_extension_should_raise_exception():
    """
    Case: extension is an empty string
    Covers: q2=A3 (invalid), should raise UnsafeExtensionError
    Expected: Exception raised for unsafe extension
    """
    with pytest.raises(_UnsafeExtensionError):
        prepend_extension("video", "")


# --- Test Case 6 ---
def test_empty_filename_valid_extension_with_dot():
    """
    Case: filename is '', extension is '.mp4'
    Covers: q4=A (empty filename), q2=A2 (extension with dot)
    Expected: Result is '..mp4' (one dot from join, one from ext)
    """
    result = prepend_extension("", ".mp4")
    assert result == "..mp4"


# --- Test Case 7 --- Normal alphanumeric filename and lowercase valid extension
def test_normal_filename_and_ext():
    result = prepend_extension("video", "mp4")
    assert result == "video.mp4"

# --- Test Case 8 --- Extension includes leading dot
def test_extension_with_dot():
    result = prepend_extension("video", ".mp4")
    assert result == "video..mp4"

# --- Test Case 9 --- Filename ends with the same extension (should append again)
def test_filename_ends_with_same_ext():
    result = prepend_extension("video.mp4", "mp4")
    assert result == "video.mp4.mp4"

# --- Test Case 10 --- Extension is valid but uppercase
def test_uppercase_extension():
    result = prepend_extension("document", "AVI")
    assert result == "document.AVI"

# --- Test Case 11 --- Extension is .bin (special cased in sanitize_extension)
def test_bin_extension_transforms_to_unknown_video():
    result = prepend_extension("dump", "bin")
    assert result == "dump.unknown_video"

# --- Test Case 12 --- Empty filename, valid extension
def test_empty_filename_valid_ext():
    result = prepend_extension("", ".mp4")
    assert result == "..mp4"
