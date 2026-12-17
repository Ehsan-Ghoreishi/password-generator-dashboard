"""Password generators used by the Streamlit dashboard."""

import secrets
import string
from abc import ABC, abstractmethod
from typing import Optional, Sequence


class PasswordGenerator(ABC):
    """Common interface for all generators."""

    @abstractmethod
    def generate(self) -> str:
        """Return a newly generated password."""


class PinGenerator(PasswordGenerator):
    def __init__(self, length: int):
        if length < 1:
            raise ValueError("length must be at least 1")
        self.length = length

    def generate(self) -> str:
        return "".join(secrets.choice(string.digits) for _ in range(self.length))


class RandomPasswordGenerator(PasswordGenerator):
    def __init__(
        self,
        length: int = 8,
        include_numbers: bool = False,
        include_symbols: bool = False,
    ):
        if length < 1:
            raise ValueError("length must be at least 1")
        self.length = length
        self.characters = string.ascii_letters
        if include_numbers:
            self.characters += string.digits
        if include_symbols:
            self.characters += string.punctuation

    def generate(self) -> str:
        return "".join(secrets.choice(self.characters) for _ in range(self.length))


def load_default_vocabulary() -> list:
    """Load the NLTK English word list, downloading it on first use."""
    import nltk

    try:
        return nltk.corpus.words.words()
    except LookupError:
        nltk.download("words", quiet=True)
        return nltk.corpus.words.words()


class MemorablePasswordGenerator(PasswordGenerator):
    def __init__(
        self,
        num_of_words: int,
        separator: str = "_",
        capitalize: bool = False,
        vocabulary: Optional[Sequence[str]] = None,
    ):
        if num_of_words < 1:
            raise ValueError("num_of_words must be at least 1")
        if vocabulary is None:
            vocabulary = load_default_vocabulary()
        if len(vocabulary) == 0:
            raise ValueError("vocabulary must not be empty")
        self.vocabulary = list(vocabulary)
        self.num_of_words = num_of_words
        self.separator = separator
        self.capitalize = capitalize

    def generate(self) -> str:
        words = [secrets.choice(self.vocabulary) for _ in range(self.num_of_words)]
        if self.capitalize:
            words = [word.capitalize() for word in words]
        return self.separator.join(words)
