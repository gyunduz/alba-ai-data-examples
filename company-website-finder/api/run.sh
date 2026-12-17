#!/usr/bin/env bash
# Runs albamediagroup/alba-company-website-finder on Apify and prints the results as JSON.
# Needs: an Apify account and APIFY_TOKEN in your environment. Never commit your token.
# MAX_CHARGE_USD caps what this run may charge (pay-per-event pricing).
set -euo pipefail
: "${APIFY_TOKEN:?Set APIFY_TOKEN first: export APIFY_TOKEN=...}"
INPUT_FILE="${1:-$(dirname "$0")/../input.example.json}"
MAX_CHARGE_USD="${MAX_CHARGE_USD:-0.50}"
curl -sS -X POST \
  "https://api.apify.com/v2/acts/albamediagroup~alba-company-website-finder/run-sync-get-dataset-items?timeout=280&maxTotalChargeUsd=${MAX_CHARGE_USD}" \
  -H "Authorization: Bearer ${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  --data-binary @"${INPUT_FILE}"
