# Syntecxhub_Sql_Check
# Syntecxhub — SQL Injection Scanner (`Syntecxhub_Sql_Check.py`)

A lightweight Python script for **CyberSecurity Task 3 — Project 1** that sends non-destructive diagnostic probes to authorized web inputs, checks responses for common SQL error indicators, applies request pacing, and logs results to `sqli_results.csv`[cite: 4, 5].

## Features
- Normalizes target URLs (adds `http://` if omitted) and mutates a chosen query parameter.
- Supports optional session cookies (for authenticated lab apps such as DVWA).
- Checks responses against common SQL error signatures.
- Rate-limits requests with a configurable delay.
- Exports findings (`param`, `payload`, `status`, `indicator`, `url`) to CSV.

## Requirements
- Python 3.9+
- `requests`

Install dependencies:
```bash
pip install requests
```

## Usage
1. Start your local lab environment (e.g., XAMPP/Apache or a DVWA container) and confirm the page loads in your browser.
2. Run the script:
   ```bash
   python simple_sqli_check.py
   ```
3. Provide the prompts when asked:
   - **Target URL:** `http://127.0.0.1/dvwa/vulnerabilities/sqli/?id=1&Submit=Submit`
   - **Parameter:** `id` (or press **Enter** to accept the default)
   - **Cookies (optional):** `PHPSESSID=<your_id>; security=low`

## Sample CSV Output
```csv
param,payload,status,indicator,url
id,',200,sql syntax,[http://127.0.0.1/dvwa/vulnerabilities/sqli/?id=%27&Submit=Submit](http://127.0.0.1/dvwa/vulnerabilities/sqli/?id=%27&Submit=Submit)
```

## Troubleshooting
- **`No scheme supplied`:** Include `http://` or `https://` at the start of the URL.
- **`Max retries exceeded` / connection refused:** Your local web server is stopped or running on a different port (for example, `127.0.0.1:8080`).
- **Wrong `param` in CSV:** Enter the parameter name (such as `id`), not a numeric value.

## Legal & Ethical Notice
Only test targets you own or have explicit permission to assess (such as DVWA or local test apps)[cite: 5].

## Remediation Summary
- Use parameterized queries / prepared statements instead of string concatenation.
- Apply least-privilege database credentials.
- Disable verbose SQL error output in production.

## Internship Submission
- Repository naming format: `Syntecxhub_Project_Name`
- Share progress on LinkedIn mentioning `@Syntecxhub` and submit via the official internship form[cite: 4, 7].
