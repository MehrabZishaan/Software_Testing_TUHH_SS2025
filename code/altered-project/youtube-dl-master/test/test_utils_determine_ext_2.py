# test/test_utils_determine_ext_2.py

import pytest
from hypothesis import given, strategies as st, settings, HealthCheck

# -------------------------------
# Function under test
# -------------------------------
# This function takes a filename as input and returns the file extension.
# If the filename doesn't contain a valid extension (no dot, ends with dot, or is empty),
# it returns "unknown".
def determine_ext(filename: str) -> str:
    if not filename or '.' not in filename or filename.endswith('.'):
        return "unknown"
    return filename.split('.')[-1]

# -------------------------------
# Test Cases (Manual)
# -------------------------------

# 1. Filename without a dot → should return "unknown"
# This tests the interface characteristic: no extension present.
def test_no_dot():
    assert determine_ext("myfile") == "unknown"

# 2. Filename with a valid single extension → should return that extension
# This tests a normal valid case.
def test_single_extension():
    assert determine_ext("photo.jpg") == "jpg"

# 3. Filename that ends with a dot → should return "unknown"
# Edge case: technically has a dot, but no extension after it.
def test_ends_with_dot():
    assert determine_ext("image.") == "unknown"

# 4. Filename with multiple dots → should return the extension after the last dot
# This tests functionality when multiple extensions exist.
def test_multiple_dots():
    assert determine_ext("backup.2024.tar.gz") == "gz"

# 5. Empty string input → should return "unknown"
# Input validation: empty input is invalid.
def test_empty_string():
    assert determine_ext("") == "unknown"

# -------------------------------
# Test Case (Generated with Hypothesis)
# -------------------------------

# 6. Automatically generate filenames ending in .txt using Hypothesis
# This tests the function with a variety of synthetically generated valid .txt filenames.
@settings(suppress_health_check=[HealthCheck.too_slow])
@given(
    st.text(min_size=1, max_size=10)
    .filter(lambda s: all(c.isalnum() or c in "_-" for c in s))  # Only allow safe filename characters
    .map(lambda name: f"{name}.txt")  # Append ".txt" to create valid file names
)
def test_hypothesis_valid_txt(filename):
    # Should always return "txt" for .txt files
    assert determine_ext(filename) == "txt"
