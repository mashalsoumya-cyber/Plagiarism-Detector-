# Interview Preparation

## 1. Explain your project.

I built a plagiarism detection system that compares an original document and a submitted document. It preprocesses text, detects copied sentences using KMP, finds matching text windows using Rabin-Karp, calculates shingle-based similarity, and generates a plagiarism report with a final score.

## 2. What problem does this project solve?

It helps detect copied or near-duplicate content in documents, which is useful for colleges, EdTech platforms, publishers, and content review teams.

## 3. Which DSA concepts are used?

Strings, hashing, arrays, sets, maps, sliding window, KMP, Rabin-Karp, and file handling.

## 4. What is KMP?

KMP is a string matching algorithm that uses an LPS table to search for a pattern without repeating unnecessary comparisons.

## 5. What is the LPS array?

LPS means longest prefix suffix. It stores how much of the pattern can be reused after a mismatch.

## 6. What is Rabin-Karp?

Rabin-Karp is a pattern matching algorithm that uses hash values and a rolling window to compare substrings efficiently.

## 7. Why use hashing?

Hashing helps compare text segments quickly. Instead of checking every character first, the algorithm compares hash values and verifies only possible matches.

## 8. How is plagiarism percentage calculated?

The score is calculated from exact sentence coverage, shingle similarity, and matched word coverage.

## 9. What challenges did you face?

Important challenges include text cleaning, punctuation handling, avoiding false positives, and finding both full-sentence and partial matches.

## 10. How can it be improved?

It can be extended with PDF/DOCX support, a web dashboard, multiple reference documents, semantic similarity, and highlighted HTML reports.
