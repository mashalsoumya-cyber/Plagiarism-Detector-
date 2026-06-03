# Plagiarism Detector Using String Matching Algorithms

## Simple Explanation

A plagiarism detector compares an original document with a submitted document and finds copied or highly similar text. It helps teachers, universities, publishers, and content platforms identify whether submitted work is original.

## Technical Explanation

This project preprocesses both documents, converts them into normalized text, applies exact string matching with KMP, applies rolling-hash matching with Rabin-Karp, compares word shingles with Jaccard similarity, and calculates a plagiarism percentage.

## Workflow

Input documents -> text preprocessing -> string matching -> similarity calculation -> plagiarism percentage -> matched content -> final report.

## DSA Concepts

- Strings
- Arrays and lists
- Hashing
- Sliding window
- Sets and maps
- KMP algorithm
- Rabin-Karp algorithm
- File handling

## Architecture

```text
documents/original.txt
documents/submitted.txt
        |
        v
Text reader -> preprocessing -> KMP + Rabin-Karp + shingles
        |
        v
Score calculator -> terminal result -> reports/plagiarism_report.txt
```
