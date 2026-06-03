"""Text preprocessing utilities."""

from __future__ import annotations

import re
import unicodedata


def normalize_text(text: str) -> str:
    """Lowercase text, remove punctuation, and collapse whitespace."""
    normalized_chars: list[str] = []

    for char in unicodedata.normalize("NFKC", text):
        if char.isalnum() or char.isspace():
            normalized_chars.append(char.lower() if not char.isspace() else " ")

    return re.sub(r"\s+", " ", "".join(normalized_chars)).strip()


def split_sentences(text: str) -> list[str]:
    """Split raw text into readable sentence-like chunks."""
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [part.strip() for part in parts if part.strip()]


def tokenize(text: str) -> list[str]:
    """Return normalized word tokens."""
    return normalize_text(text).split()
