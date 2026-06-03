# Plagiarism Detector Using String Matching Algorithms

Beginner-friendly DSA project that detects copied or highly similar text using classic string matching algorithms.

## Features

- Reads original and submitted text files
- Cleans and normalizes text
- Detects exact sentence matches using KMP
- Detects matching text windows using Rabin-Karp rolling hash
- Calculates shingle-based Jaccard similarity
- Generates a plagiarism percentage
- Saves a final report in `reports/plagiarism_report.txt`

## Tech Stack

Python 3 with the standard library only.

## Folder Structure

```text
Plagiarism-Detector-String-Matching/
|-- documents/
|-- src/
|-- outputs/
|-- images/
|-- reports/
|-- docs/
|-- README.md
|-- requirements.txt
|-- .gitignore
`-- main.py
```

## How To Run

```bash
python main.py
```

Run the browser dashboard:

```bash
python dashboard.py
```

Then open:

```text
http://127.0.0.1:8000
```

Dashboard features:

- Simple two-document input screen
- One-click Analyze button
- Clear plagiarism score
- Risk level
- Matched sentence list
- Full generated report view

Run with custom files:

```bash
python main.py --original documents/original.txt --submitted documents/submitted.txt
```

## Sample Output

```text
Plagiarism Detector Using String Matching Algorithms
=======================================================
Plagiarism score : 65.00%
Risk level       : Moderate plagiarism risk
Report saved     : reports/plagiarism_report.txt
```

## DSA Concepts Used

- KMP string matching
- Rabin-Karp rolling hash
- Sliding window
- Hash maps and sets
- Tokenization
- File handling

## GitHub Upload Steps

```bash
git init
git add .
git commit -m "Initial plagiarism detector project"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/Plagiarism-Detector-String-Matching.git
git push -u origin main
```

Recommended repository name: `Plagiarism-Detector-String-Matching`

Recommended description: `DSA-based plagiarism detector using KMP, Rabin-Karp, hashing, and shingling.`

Recommended topics: `python`, `dsa`, `string-matching`, `kmp`, `rabin-karp`, `plagiarism-detection`
