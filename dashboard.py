from __future__ import annotations

import html
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs

from main import analyze


ROOT = Path(__file__).parent
ORIGINAL = ROOT / "documents" / "original.txt"
SUBMITTED = ROOT / "documents" / "submitted.txt"
REPORT = ROOT / "reports" / "plagiarism_report.txt"


PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Plagiarism Detector</title>
  <style>
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: Arial, Helvetica, sans-serif;
      color: #1f2933;
      background: #f4f7f9;
    }
    header {
      background: #ffffff;
      border-bottom: 1px solid #d9e2e7;
      padding: 20px;
      text-align: center;
    }
    h1 {
      margin: 0 0 6px;
      font-size: 28px;
    }
    .subtitle {
      color: #64748b;
      font-size: 15px;
    }
    main {
      max-width: 1100px;
      margin: 0 auto;
      padding: 20px;
    }
    .notice {
      background: #ecfdf5;
      border: 1px solid #a7f3d0;
      border-radius: 8px;
      padding: 12px 14px;
      margin-bottom: 16px;
      color: #065f46;
      font-weight: 700;
    }
    .card {
      background: #ffffff;
      border: 1px solid #d9e2e7;
      border-radius: 8px;
      padding: 16px;
      margin-bottom: 16px;
      box-shadow: 0 8px 24px rgba(15, 23, 42, 0.06);
    }
    .grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 14px;
    }
    label {
      display: block;
      font-weight: 700;
      margin-bottom: 8px;
    }
    textarea {
      width: 100%;
      min-height: 260px;
      resize: vertical;
      border: 1px solid #cbd5df;
      border-radius: 8px;
      padding: 12px;
      font: 14px/1.5 Consolas, "Courier New", monospace;
      color: #1f2933;
      background: #fbfdfe;
    }
    textarea:focus {
      outline: none;
      border-color: #0f766e;
      box-shadow: 0 0 0 3px rgba(15, 118, 110, 0.14);
    }
    .actions {
      display: flex;
      align-items: center;
      gap: 10px;
      margin-top: 14px;
      flex-wrap: wrap;
    }
    button, .link-button {
      border: 0;
      border-radius: 8px;
      padding: 11px 16px;
      font-weight: 700;
      cursor: pointer;
      text-decoration: none;
      display: inline-block;
    }
    button {
      background: #0f766e;
      color: white;
    }
    button:hover { background: #0c5f58; }
    .link-button {
      background: #eef2f6;
      color: #1f2933;
    }
    .results {
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 12px;
    }
    .result-box {
      border: 1px solid #d9e2e7;
      border-radius: 8px;
      padding: 14px;
      background: #fbfdfe;
    }
    .result-label {
      color: #64748b;
      font-size: 13px;
      font-weight: 700;
    }
    .result-value {
      margin-top: 6px;
      font-size: 24px;
      font-weight: 800;
    }
    .matched {
      margin: 0;
      padding-left: 20px;
      line-height: 1.55;
    }
    pre {
      white-space: pre-wrap;
      overflow: auto;
      background: #111827;
      color: #f8fafc;
      border-radius: 8px;
      padding: 14px;
      font: 13px/1.5 Consolas, "Courier New", monospace;
    }
    .help {
      color: #64748b;
      font-size: 14px;
      line-height: 1.5;
    }
    @media (max-width: 820px) {
      .grid, .results { grid-template-columns: 1fr; }
      main { padding: 14px; }
    }
  </style>
</head>
<body>
  <header>
    <h1>Plagiarism Detector</h1>
    <div class="subtitle">Simple DSA project using KMP, Rabin-Karp, hashing, and similarity scoring</div>
  </header>
  <main>
    <div class="notice">No login required. Edit the documents and click Analyze.</div>
    <form method="post" action="/analyze" class="card">
      <div class="grid">
        <div>
          <label for="original">Original Document</label>
          <textarea id="original" name="original">__ORIGINAL__</textarea>
        </div>
        <div>
          <label for="submitted">Submitted Document</label>
          <textarea id="submitted" name="submitted">__SUBMITTED__</textarea>
        </div>
      </div>
      <div class="actions">
        <button type="submit">Analyze</button>
        <a class="link-button" href="/">Clear Result</a>
        <span class="help">Report is saved in reports/plagiarism_report.txt</span>
      </div>
    </form>
    __RESULT__
  </main>
</body>
</html>
"""


def parse_metrics(report: str) -> dict[str, str]:
    metrics = {}
    for line in report.splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            metrics[key.strip()] = value.strip()
    return metrics


def section_lines(report: str, heading: str) -> list[str]:
    lines = report.splitlines()
    try:
        start = lines.index(heading) + 2
    except ValueError:
        return []

    output: list[str] = []
    for line in lines[start:]:
        if not line.strip():
            break
        if set(line.strip()) == {"-"}:
            continue
        output.append(line)
    return output


def render_page(result_html: str = "") -> bytes:
    page = PAGE.replace("__ORIGINAL__", html.escape(ORIGINAL.read_text(encoding="utf-8")))
    page = page.replace("__SUBMITTED__", html.escape(SUBMITTED.read_text(encoding="utf-8")))
    page = page.replace("__RESULT__", result_html)
    return page.encode("utf-8")


def result_section(terminal_output: str, report: str) -> str:
    metrics = parse_metrics(report)
    matched = section_lines(report, "KMP Exact Sentence Matches")
    matched_html = "\n".join(f"<li>{html.escape(item)}</li>" for item in matched[:5])
    if not matched_html:
        matched_html = "<li>No exact copied sentence found.</li>"

    kmp = terminal_output.split("KMP matches      : ")[-1].splitlines()[0] if "KMP matches" in terminal_output else "0"
    rk = terminal_output.split("Rabin-Karp hits  : ")[-1].splitlines()[0] if "Rabin-Karp hits" in terminal_output else "0"

    return f"""
    <section class="card">
      <h2>Result</h2>
      <div class="results">
        <div class="result-box">
          <div class="result-label">Plagiarism Score</div>
          <div class="result-value">{html.escape(metrics.get("Final Score", "0%"))}</div>
        </div>
        <div class="result-box">
          <div class="result-label">Risk Level</div>
          <div class="result-value">{html.escape(metrics.get("Risk Level", "Unknown"))}</div>
        </div>
        <div class="result-box">
          <div class="result-label">KMP Matches</div>
          <div class="result-value">{html.escape(kmp)}</div>
        </div>
        <div class="result-box">
          <div class="result-label">Rabin-Karp Hits</div>
          <div class="result-value">{html.escape(rk)}</div>
        </div>
      </div>
    </section>
    <section class="card">
      <h2>Matched Sentences</h2>
      <ol class="matched">{matched_html}</ol>
    </section>
    <section class="card">
      <h2>Full Report</h2>
      <pre>{html.escape(report)}</pre>
    </section>
    """


class DashboardHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(render_page())

    def do_POST(self) -> None:
        if self.path != "/analyze":
            self.send_error(404)
            return

        length = int(self.headers.get("Content-Length", "0"))
        form = parse_qs(self.rfile.read(length).decode("utf-8"))
        original_text = form.get("original", [""])[0].replace("\r\n", "\n").strip() + "\n"
        submitted_text = form.get("submitted", [""])[0].replace("\r\n", "\n").strip() + "\n"
        ORIGINAL.write_text(original_text, encoding="utf-8")
        SUBMITTED.write_text(submitted_text, encoding="utf-8")

        terminal_output = analyze(ORIGINAL, SUBMITTED, REPORT, shingle_size=5, window_size=45)
        report = REPORT.read_text(encoding="utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(render_page(result_section(terminal_output, report)))

    def log_message(self, format: str, *args: object) -> None:
        print(json.dumps({"client": self.address_string(), "message": format % args}))


def main() -> None:
    server = ThreadingHTTPServer(("127.0.0.1", 8000), DashboardHandler)
    print("Dashboard running at http://127.0.0.1:8000")
    print("No login required. Open this URL in your browser.")
    server.serve_forever()


if __name__ == "__main__":
    main()
