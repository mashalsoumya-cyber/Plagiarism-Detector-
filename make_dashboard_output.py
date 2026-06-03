from __future__ import annotations

import html
from pathlib import Path

from main import analyze


ROOT = Path(__file__).parent
ORIGINAL = ROOT / "documents" / "original.txt"
SUBMITTED = ROOT / "documents" / "submitted.txt"
REPORT = ROOT / "reports" / "plagiarism_report.txt"
OUTPUT = ROOT / "outputs" / "dashboard_result.html"


def metric(report: str, key: str) -> str:
    for line in report.splitlines():
        if line.startswith(key):
            return line.split(":", 1)[1].strip()
    return ""


def main() -> None:
    terminal_output = analyze(ORIGINAL, SUBMITTED, REPORT, shingle_size=5, window_size=45)
    report = REPORT.read_text(encoding="utf-8")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(
        f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Plagiarism Detector Result</title>
  <style>
    body {{
      margin: 0;
      font-family: Arial, Helvetica, sans-serif;
      background: #f7fafb;
      color: #172026;
    }}
    header {{
      background: #ffffff;
      border-bottom: 1px solid #d9e2e7;
      padding: 18px 24px;
    }}
    main {{
      max-width: 1100px;
      margin: 0 auto;
      padding: 22px;
    }}
    h1 {{ margin: 0; font-size: 25px; }}
    .cards {{
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 12px;
      margin-bottom: 18px;
    }}
    .card {{
      background: #ffffff;
      border: 1px solid #d9e2e7;
      border-radius: 8px;
      padding: 14px;
    }}
    .metric {{
      margin-top: 6px;
      font-size: 26px;
      font-weight: 800;
    }}
    pre {{
      background: #ffffff;
      border: 1px solid #d9e2e7;
      border-radius: 8px;
      padding: 16px;
      white-space: pre-wrap;
      overflow: auto;
      font: 14px/1.5 Consolas, "Courier New", monospace;
    }}
    @media (max-width: 760px) {{
      .cards {{ grid-template-columns: 1fr; }}
    }}
  </style>
</head>
<body>
  <header><h1>Plagiarism Detector Dashboard Result</h1></header>
  <main>
    <section class="cards">
      <div class="card"><div>Plagiarism Score</div><div class="metric">{html.escape(metric(report, "Final Score"))}</div></div>
      <div class="card"><div>Risk Level</div><div class="metric">{html.escape(metric(report, "Risk Level"))}</div></div>
      <div class="card"><div>Exact Coverage</div><div class="metric">{html.escape(metric(report, "Exact Coverage"))}</div></div>
      <div class="card"><div>Matched Coverage</div><div class="metric">{html.escape(metric(report, "Matched Coverage"))}</div></div>
    </section>
    <h2>Terminal Execution</h2>
    <pre>{html.escape(terminal_output)}</pre>
    <h2>Final Report</h2>
    <pre>{html.escape(report)}</pre>
  </main>
</body>
</html>
""",
        encoding="utf-8",
    )
    print(f"Dashboard result saved: {OUTPUT}")


if __name__ == "__main__":
    main()
