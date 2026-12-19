import csv
import time
from urllib.parse import parse_qs, urlencode, urlparse, urlunparse
import requests

PAYLOADS = ["'", '"', "1=1", "1' OR '1'='1"]
SQL_ERRORS = [
    "sql syntax",
    "mysql_fetch",
    "warning: mysql",
    "sqlite3",
    "postgresql",
    "ora-01756",
    "unclosed quotation mark",
]


def normalize_url(url: str) -> str:
    url = url.strip()
    if not url:
        return ""
    if not url.startswith(("http://", "https://")):
        url = "http://" + url
    return url


def build_test_url(url: str, param: str, payload: str) -> str:
    parsed = urlparse(url)
    query = parse_qs(parsed.query, keep_blank_values=True)
    query[param] = [payload]
    return urlunparse(parsed._replace(query=urlencode(query, doseq=True)))


def parse_cookies(cookie_str: str) -> dict:
    cookies = {}
    for item in cookie_str.split(";"):
        if "=" in item:
            key, val = item.split("=", 1)
            cookies[key.strip()] = val.strip()
    return cookies


def scan(
    target_url: str,
    param: str,
    output_csv: str = "sqli_results.csv",
    delay: float = 0.5,
    cookies: dict | None = None,
) -> None:
    results = []

    with requests.Session() as session:
        session.headers.update({"User-Agent": "Syntecxhub-Lab-Check/1.0"})
        if cookies:
            session.cookies.update(cookies)

        for payload in PAYLOADS:
            time.sleep(delay)
            test_url = build_test_url(target_url, param, payload)
            status = ""
            indicator = ""

            try:
                res = session.get(test_url, timeout=8)
                status = res.status_code
                body = res.text.lower()
                indicator = next((err for err in SQL_ERRORS if err in body), "")
            except requests.RequestException as exc:
                indicator = f"error: {exc}"

            results.append({
                "param": param,
                "payload": payload,
                "status": status,
                "indicator": indicator,
                "url": test_url,
            })

    with open(output_csv, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["param", "payload", "status", "indicator", "url"],
        )
        writer.writeheader()
        writer.writerows(results)

    print(f"Done. Results saved to {output_csv}")


if __name__ == "__main__":
    raw_url = input(
        "Enter target URL (e.g. http://127.0.0.1/dvwa/vulnerabilities/sqli/?id=1&Submit=Submit): "
    )
    url = normalize_url(raw_url)
    if not url:
        print("Error: URL cannot be empty.")
        raise SystemExit(1)

    parsed = urlparse(url)
    query_params = parse_qs(parsed.query, keep_blank_values=True)
    default_param = "id" if "id" in query_params else (next(iter(query_params), "id"))

    param = input(f"Parameter to test [{default_param}]: ").strip() or default_param
    cookie_input = input("Optional cookies (e.g. PHPSESSID=abc; security=low) [none]: ").strip()
    cookies = parse_cookies(cookie_input) if cookie_input else None

    scan(url, param=param, cookies=cookies)