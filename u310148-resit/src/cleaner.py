from typing import List

from src.normalize import normalize
from src.tokenizer import tokenize


class TextNormalizer:
    def __init__(self, lowercase: bool = True) -> None:
        self.lowercase = lowercase

    def normalize(self, text: str) -> str:
        return normalize(text, lowercase=self.lowercase)

    def tokenize(self, text: str) -> List[str]:
        return tokenize(text, lowercase=self.lowercase)

    def token_count(self, text: str) -> int:
        return len(self.tokenize(text))

if __name__ == "__main__":
    cleaner = TextNormalizer()
    message = "  The FAIR Principles: Findable, Accessible, Interoperable, Reusable "
    print("raw:       :", repr(message))
    print("normalized: ", cleaner.normalize(message))
    print("tokens:     ", cleaner.tokenize(message))
    print("token_count:", cleaner.token_count(message))
