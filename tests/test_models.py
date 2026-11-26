from models import Document, SearchResult

def test_document_word_count():
    doc = Document("Tiêu đề có nhiều từ", "Học máy")

    assert doc.word_count() == 2
def test_document_whitespace_is_empty():
    doc = Document("Có tiêu đề", "   ")
    assert doc.is_empty() == True
def test_search_result_contains_document():
    doc = Document("AI", "Học máy")
    res = SearchResult(document= doc, score = 0.85)
    assert res.document.title == "AI"
    assert res.document.word_count() == 2