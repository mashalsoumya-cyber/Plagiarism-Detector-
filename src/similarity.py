"""Similarity helpers based on shingles and coverage."""

from __future__ import annotations


def word_shingles(tokens: list[str], size: int = 5) -> set[tuple[str, ...]]:
    if len(tokens) < size:
        return {tuple(tokens)} if tokens else set()
    return {tuple(tokens[index : index + size]) for index in range(len(tokens) - size + 1)}


def jaccard_similarity(left: set[tuple[str, ...]], right: set[tuple[str, ...]]) -> float:
    if not left and not right:
        return 1.0
    if not left or not right:
        return 0.0
    return len(left & right) / len(left | right)


def matched_word_coverage(submitted_tokens: list[str], reference_shingles: set[tuple[str, ...]], size: int = 5) -> float:
    """Approximate how much of the submitted document appears in reference shingles."""
    if not submitted_tokens:
        return 0.0

    covered = [False] * len(submitted_tokens)
    for index in range(max(0, len(submitted_tokens) - size + 1)):
        shingle = tuple(submitted_tokens[index : index + size])
        if shingle in reference_shingles:
            for offset in range(size):
                covered[index + offset] = True

    return sum(covered) / len(covered)


def plagiarism_score(exact_coverage: float, shingle_jaccard: float, matched_coverage: float) -> float:
    """Blend exact and near-duplicate signals into a 0-100 score."""
    score = (0.45 * exact_coverage) + (0.25 * shingle_jaccard) + (0.30 * matched_coverage)
    return round(score * 100, 2)
