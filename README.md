# QA Lead Assignment

Python 3.10+ | Requests | Pytest | JSON Schema | Postman | Playwright (Python)

## Setup
Run from the extracted project directory:

```bash
python -m venv .venv
```
Activate on Windows PowerShell: `.venv\Scripts\Activate.ps1`

Activate on macOS/Linux: `source .venv/bin/activate`

```bash
python -m pip install -r requirements.txt
python -m playwright install chromium
```

## Task 1 – API script
`python fetch_posts.py`

Validates HTTP status and required keys for every post, then writes `first_five_posts.json` beside the script. Network, JSON and file errors cause a nonzero exit. The output is generated from the live API, not fabricated.

## Tasks 2 and 4 – Pytest API and UI

```bash
pytest -v
pytest -v -m "not ui"
pytest -v -m ui --headed
```

Expected collection: six API cases (including three parameterized cases) and five UI cases. HTML report: `reports/report.html`; failure screenshots and traces: `reports/artifacts/`.

Response time uses Requests elapsed time (through response headers, excluding body download). The strict two-second threshold depends on the public service and network; failures are reported, not hidden by retries. Schema permits additional fields. Playwright uses isolated page fixtures and condition-based assertions.

## Task 3 – Postman
Import `QA_Lead.postman_collection.json` into Postman. Run the collection using Collection Runner and review the test results. Optional CLI: `newman run QA_Lead.postman_collection.json` (requires Newman installed).

JSONPlaceholder simulates creation and deletion without persistence. POST checks the echoed payload; DELETE uses seeded ID 1 rather than the simulated newly created ID. No real data is deleted.

## Task 5 – Leadership
See `Leadership.md` for both scenario answers.

## Verification status
Live API, browser and Postman execution require internet access and installed dependencies. No live pass results are claimed in this submission. Run the commands above before submitting and include the generated JSON and reports if requested.
