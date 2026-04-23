from hypothesis import given, strategies as st
from youtube_dl.utils import determine_ext  # Adjust if needed
import pytest

# T1: Standard filename – should return 'pdf'
@given(st.just("resume.pdf"))
def test_ascii_filename_pdf(s):
    result = determine_ext(s)
    assert result == "pdf"

# T2: No dot in filename – should return 'unknown'
@given(st.just("readme"))
def test_filename_no_dot(s):
    result = determine_ext(s)
    assert result == "unknown"

# T3: Ends with a dot – should return empty string ''
@given(st.just("draft."))
def test_ends_with_dot(s):
    result = determine_ext(s)
    assert result == ""

# T4: Unicode and emoji – should return 'mp4'
@given(st.just("🎉party_日本語.mp4"))
def test_unicode_emoji_filename(s):
    result = determine_ext(s)
    assert result == "mp4"

# T5: Many dots – should return 'zip'
@given(st.just("data.2023.12.31.backup.zip"))
def test_multiple_dots(s):
    result = determine_ext(s)
    assert result == "zip"

# T6: Ends with .txt – should return 'txt'
@given(st.just("intentional.fail.txt"))
def test_txt_file(s):
    result = determine_ext(s)
    assert result == "txt"

# T7: Spaces around name – should return 'mp3'
@given(st.just(" my song .mp3 "))
def test_spaces_around_filename(s):
    result = determine_ext(s.strip())  # strip spaces
    assert result == "mp3"

# T8: Hidden file with ext – should return 'conf'
@given(st.just(".hidden.conf"))
def test_hidden_file(s):
    result = determine_ext(s)
    assert result == "conf"

# T9: Dotfile with no ext – should return 'unknown'
@given(st.just(".bashrc"))
def test_dotfile_without_extension(s):
    result = determine_ext(s)
    assert result == "unknown"

# T10: Surrogates with ext – should return 'log'
@given(st.just("⚙️\udc80\udcff_system.log"))
def test_surrogates_and_valid_ext(s):
    result = determine_ext(s)
    assert result == "log"

# T11: Long file with ext – should return 'mkv'
@given(st.just("movie_trailer_high_res_final_version_final2_finalFINAL.mkv"))
def test_long_filename_with_extension(s):
    result = determine_ext(s)
    assert result == "mkv"

# T12: Word doc file – should return 'docx'
@given(st.just("project.final.docx"))
def test_word_doc(s):
    result = determine_ext(s)
    assert result == "docx"
