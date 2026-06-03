"""Rabin-Karp rolling-hash matching."""

from __future__ import annotations


def rabin_karp_search(text: str, pattern: str, base: int = 256, mod: int = 1_000_000_007) -> list[int]:
    """Return positions of pattern in text using rolling hash."""
    if not text or not pattern or len(pattern) > len(text):
        return []

    pattern_len = len(pattern)
    high_power = pow(base, pattern_len - 1, mod)
    pattern_hash = 0
    window_hash = 0

    for index in range(pattern_len):
        pattern_hash = (pattern_hash * base + ord(pattern[index])) % mod
        window_hash = (window_hash * base + ord(text[index])) % mod

    matches: list[int] = []

    for start in range(len(text) - pattern_len + 1):
        if pattern_hash == window_hash and text[start : start + pattern_len] == pattern:
            matches.append(start)

        if start < len(text) - pattern_len:
            window_hash = (window_hash - ord(text[start]) * high_power) % mod
            window_hash = (window_hash * base + ord(text[start + pattern_len])) % mod

    return matches


def rabin_karp_windows(text: str, reference: str, window_size: int = 45) -> list[tuple[int, int, str]]:
    """Find shared fixed-size character windows between two normalized texts."""
    if len(text) < window_size or len(reference) < window_size:
        return []

    reference_hashes: dict[int, list[int]] = {}
    base = 256
    mod = 1_000_000_007
    high_power = pow(base, window_size - 1, mod)
    ref_hash = 0

    for char in reference[:window_size]:
        ref_hash = (ref_hash * base + ord(char)) % mod
    reference_hashes.setdefault(ref_hash, []).append(0)

    for index in range(window_size, len(reference)):
        ref_hash = (ref_hash - ord(reference[index - window_size]) * high_power) % mod
        ref_hash = (ref_hash * base + ord(reference[index])) % mod
        reference_hashes.setdefault(ref_hash, []).append(index - window_size + 1)

    text_hash = 0
    for char in text[:window_size]:
        text_hash = (text_hash * base + ord(char)) % mod

    matches: list[tuple[int, int, str]] = []

    for start in range(len(text) - window_size + 1):
        if text_hash in reference_hashes:
            for ref_start in reference_hashes[text_hash]:
                phrase = text[start : start + window_size]
                if phrase == reference[ref_start : ref_start + window_size]:
                    matches.append((start, ref_start, phrase))

        if start < len(text) - window_size:
            text_hash = (text_hash - ord(text[start]) * high_power) % mod
            text_hash = (text_hash * base + ord(text[start + window_size])) % mod

    return matches
