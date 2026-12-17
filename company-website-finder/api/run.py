"""Run albamediagroup/alba-company-website-finder on Apify and print the results.

Needs Python 3.8+ (standard library only) and APIFY_TOKEN in your environment.
Never hard-code or commit your token.
Usage: python run.py [input.json]
"""
import json, os, sys, urllib.request

ACTOR = "albamediagroup~alba-company-website-finder"
MAX_CHARGE_USD = os.environ.get("MAX_CHARGE_USD", "0.50")  # spending cap for this run

def main():
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Set APIFY_TOKEN first.")
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "input.example.json")
    with open(path, encoding="utf-8") as f:
        body = f.read().encode("utf-8")
    url = (f"https://api.apify.com/v2/acts/{ACTOR}/run-sync-get-dataset-items"
           f"?timeout=280&maxTotalChargeUsd={MAX_CHARGE_USD}")
    req = urllib.request.Request(url, data=body, method="POST", headers={
        "Authorization": f"Bearer {token}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        items = json.load(r)
    print(json.dumps(items, indent=2, ensure_ascii=False))
    print(f"{len(items)} items", file=sys.stderr)

if __name__ == "__main__":
    main()
