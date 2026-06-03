from __future__ import annotations

import argparse
from pathlib import Path

from src.kmp import kmp_search
from src.preprocess import normalize_text, split_sentences, tokenize
from src.rabin_karp import rabin_karp_windows
from src.report import build_report, risk_label
from src.similarity import jaccard_similarity, matched_word_coverage, plagiarism_score, word_shingles


def read_text(path: Path) -> str:
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")
    return path.read_text(encoding="utf-8")


def analyze(original_path: Path, submitted_path: Path, report_path: Path, shingle_size: int, window_size: int) -> str:
    original_raw = read_text(original_path)
    submitted_raw = read_text(submitted_path)

    original_normalized = normalize_text(original_raw)
    submitted_normalized = normalize_text(submitted_raw)

    original_tokens = tokenize(original_raw)
    submitted_tokens = tokenize(submitted_raw)

    original_shingles = word_shingles(original_tokens, shingle_size)
    submitted_shingles = word_shingles(submitted_tokens, shingle_size)
    jaccard = jaccard_similarity(original_shingles, submitted_shingles)
    coverage = matched_word_coverage(submitted_tokens, original_shingles, shingle_size)

    kmp_matches: list[str] = []
    matched_sentence_chars = 0
    for sentence in split_sentences(submitted_raw):
        normalized_sentence = normalize_text(sentence)
        if len(normalized_sentence) >= 25 and kmp_search(original_normalized, normalized_sentence):
            kmp_matches.append(sentence)
            matched_sentence_chars += len(normalized_sentence)

    exact_coverage = matched_sentence_chars / max(1, len(submitted_normalized))
    rk_matches = rabin_karp_windows(submitted_normalized, original_normalized, window_size)
    rk_phrases = []
    seen = set()
    for _, _, phrase in rk_matches:
        if phrase not in seen:
            rk_phrases.append(phrase)
            seen.add(phrase)

    score = plagiarism_score(exact_coverage, jaccard, coverage)

    report = build_report(
        str(original_path),
        str(submitted_path),
        score,
        kmp_matches,
        rk_phrases,
        jaccard,
        exact_coverage,
        coverage,
    )
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(report, encoding="utf-8")

    terminal_lines = [
        "Plagiarism Detector Using String Matching Algorithms",
        "=" * 55,
        f"Original document : {original_path}",
        f"Submitted document: {submitted_path}",
        f"Plagiarism score : {score:.2f}%",
        f"Risk level       : {risk_label(score)}",
        f"KMP matches      : {len(kmp_matches)} full sentence(s)",
        f"Rabin-Karp hits  : {len(rk_phrases)} unique window(s)",
        f"Report saved     : {report_path}",
    ]
    return "\n".join(terminal_lines)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Detect plagiarism using classic string matching algorithms.")
    parser.add_argument("--original", default="documents/original.txt", help="Path to the original/reference document.")
    parser.add_argument("--submitted", default="documents/submitted.txt", help="Path to the submitted document.")
    parser.add_argument("--report", default="reports/plagiarism_report.txt", help="Path where the report should be saved.")
    parser.add_argument("--shingle-size", type=int, default=5, help="Number of words per shingle.")
    parser.add_argument("--window-size", type=int, default=45, help="Rabin-Karp character window size.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    output = analyze(
        Path(args.original),
        Path(args.submitted),
        Path(args.report),
        args.shingle_size,
        args.window_size,
    )
    print(output)


if __name__ == "__main__":
    main()
