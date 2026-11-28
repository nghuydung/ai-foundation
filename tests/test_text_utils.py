from text_utils import normalize_text, clean_names, normalize_document_text
import pytest

def test_normalize_text():
    res = normalize_text(" PYTHON  ")
    assert res == "python"
@pytest.fixture
def sample_names() -> list[str]:
    return ["  AN ", "", "   ", " Bình "]
def test_clean_names_preserves_input(sample_names):
    res = clean_names(sample_names)
    assert res == ["an","bình"]
    assert sample_names == ["  AN ", "", "   ", " Bình "]

@pytest.mark.parametrize(
    "raw, expected",
    [
        (" Học  AI  ", "Học AI"),
        ("  ", ""),
        ("Tiếng Việt","Tiếng Việt"),
        ("Tie\u0302\u0301ng Vie\u0323\u0302t", "Tiếng Việt"),
    ]
)
def test_normalize_document_text(raw, expected):
    result = normalize_document_text(raw)
    assert result == expected