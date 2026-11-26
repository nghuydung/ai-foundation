from text_utils import normalize_text, clean_names
def test_normalize_text():
    res = normalize_text(" PYTHON  ")
    assert res == "python"
def test_clean_names_preserves_input():
    names = ["  AN ", "", "   ", " Bình "]
    temp = names.copy()
    temp = clean_names(temp)
    assert temp == ["an","bình"]