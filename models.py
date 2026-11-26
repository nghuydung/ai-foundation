from dataclasses import dataclass

@dataclass
class Document:
    title: str
    text: str

    def word_count(self) -> int:
        return len(self.text.split())

    def is_empty(self) -> bool:
        return self.text.strip() == ""

@dataclass
class Query:
    text:str

@dataclass
class SearchResult:
    document: Document
    score: float
    