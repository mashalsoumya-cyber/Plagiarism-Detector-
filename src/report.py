"""Report formatting."""

from __future__ import annotations

from datetime import datetime


def risk_label(score: float) -> str:
    if score >= 75:
        return "High plagiarism risk"
    if score >= 45:
        return "Moderate plagiarism risk"
    if score >= 20:
        return "Low plagiarism risk"
    return "Minimal plagiarism risk"


def build_report(
    original_path: str,
    submitted_path: str,
    score: float,
    kmp_sentence_matches: list[str],
    rabin_karp_matches: list[str],
    jaccard: float,
    exact_coverage: float,
    matched_coverage: float,
) -> str:
    lines = [
        "PLAGIARISM DETECTION REPORT",
        "=" * 29,
        f"Generated At       : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"Original Document  : {original_path}",
        f"Submitted Document : {submitted_path}",
        "",
        f"Final Score        : {score:.2f}%",
        f"Risk Level         : {risk_label(score)}",
        f"Exact Coverage     : {exact_coverage * 100:.2f}%",
        f"Shingle Jaccard    : {jaccard * 100:.2f}%",
        f"Matched Coverage   : {matched_coverage * 100:.2f}%",
        "",
        "KMP Exact Sentence Matches",
        "-" * 26,
    ]

    if kmp_sentence_matches:
        lines.extend(f"{index}. {match}" for index, match in enumerate(kmp_sentence_matches, start=1))
    else:
        lines.append("No full-sentence exact matches found.")

    lines.extend(["", "Rabin-Karp Window Matches", "-" * 25])
    if rabin_karp_matches:
        lines.extend(f"{index}. {match}" for index, match in enumerate(rabin_karp_matches[:10], start=1))
    else:
        lines.append("No fixed-window exact matches found.")

    lines.extend(
        [
            "",
            "DSA Concepts Used",
            "-" * 17,
            "String matching, KMP, Rabin-Karp, rolling hash, sliding window, sets, maps, file handling.",
        ]
    )

    return "\n".join(lines) + "\n"
