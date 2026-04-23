# 🔧 Setup Instructions

1. **Clone the Repository**  
   Ensure you are inside the project directory.

   ```bash
   git clone https://github.com/your-group-repo/youtube-dl-random-tests.git
   cd group-06/code/altered-project/youtube-dl-master
   ```

---

# Hypothesis-Based Random Testing for `youtube_dl`

# Member 1: Md Shohanur Rahman

## File Name: ⁠ test_utils_encode.py ⁠

This test suite applies _property-based testing using the Hypothesis library_ to the ⁠ encodeFilename() ⁠ function in the ⁠ youtube_dl.utils ⁠ module. The tests are designed to verify that filename encoding produces valid and consistent outputs across a broad range of randomly generated inputs. This includes checking for type consistency, absence of surrogate characters, preservation of ASCII characters, and correct handling of edge cases like empty strings. These tests were developed as part of the Software Testing course (Summer 2024) to explore robustness and fault tolerance in filename processing utilities.

### Included Test Cases

- ⁠Ensures that ⁠ encodeFilename() ⁠ always returns a string.
- ⁠Confirms that surrogate characters are not present in the result.
- ⁠Validates that ASCII characters are preserved after encoding.
- Checks that an empty string input returns an empty string.

---

# Run the Tests

To execute the tests, use the following command:

```bash
pytest test/test_utils_encode.py
```

# Member 2: Md Rezwan A Rownok

## File Name: `test_utils_sanitize.py`

This test suite applies **property-based testing using the Hypothesis library** to the `sanitize_filename()` function in the `youtube_dl.utils` module. The goal is to verify that the filename sanitization logic behaves correctly across a wide variety of randomly generated input strings. This includes handling of newline characters, preservation of alphanumeric characters, and general robustness against malformed or unexpected input. These tests were created as part of the Software Testing course (Summer 2024) to demonstrate the effectiveness of randomized input testing for real-world utilities.

### Included Test Cases

- Ensures the sanitized filename is always a string.
- Confirms the result is never `None`.
- Verifies that newline characters are removed.
- Checks that alphanumeric characters and spaces are preserved or safely converted.

---

# Run the Tests

To execute the tests, use the following command:

```bash
pytest test/test_utils_sanitize.py
```


---

# Member 3: Md Abdul Hamid

## File Name: `test_utils_determine_ext.py`

This test suite applies **property-based testing using the Hypothesis library** to the `determine_ext()` function from the `youtube_dl.utils` module. The goal is to verify that the file extension detection logic works correctly across a wide range of randomly generated strings. These tests examine how the function handles input edge cases like spaces, numeric-only extensions, and strings consisting of only dots or spaces. This test suite was developed as part of the Software Testing course (Summer 2024) to evaluate the reliability and defensive behavior of media file extension detection utilities.

### Included Test Cases

- Ensures the returned extension is a string with no leading dots or internal spaces.
- Verifies that empty or dot-only inputs return `"unknown_video"`.
- Confirms that internal and surrounding spaces are stripped during processing.
- Checks that numeric strings are either returned as-is (if valid) or `"unknown_video"`.

---

# Run the Tests

To execute the tests, use the following command:

```bash
pytest test/test_utils_determine_ext.py
```

## Member 4: Md Mehrabul Islam Zeshan

### File Name: `test_utils_prepend_extension.py`

This test suite uses **Hypothesis-based property testing** to validate the behavior of the `prepend_extension()` function in the `youtube_dl.utils` module. These tests ensure correct handling of file extensions under various input conditions, including duplicates, missing dots, and string type preservation. The tests aim to evaluate how the function behaves with unpredictable and diverse input data.

#### Included Test Cases

- **Appends extension** if missing and does not already exist at the end.
- **Does not deduplicate** extensions if the same extension already exists.
- **Differentiates between** extensions passed with or without a dot.
- **Always returns** a result of type `str`.

#### Run the Tests

```bash
pytest test/test_utils_prepend_extension.py
```