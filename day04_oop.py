from models import Document, Query, SearchResult


if __name__ == "__main__":
    doc = Document("AI", "Học máy")
    query = Query("Học AI")
    result = SearchResult(document=doc, score=0.85)

    print(query)
    print("Tiêu đề:", result.document.title)
    print("Số từ:", result.document.word_count())
    print("Điểm:", result.score)