#!/usr/bin/env python3
"""Indexed Multichain Explorer API + 1-Step Keyless Crypto Top-Up demo for xrpc.sh (v1.5.2).

Zero external dependencies (Python 3.8+ stdlib only).
Supports Optimism (scan.xrpc.sh), Avalanche C-Chain (scan-avax.xrpc.sh), and Arbitrum One (scan-arb.xrpc.sh).
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request

BASE_URL = os.environ.get("XRPC_BASE_URL", "https://xrpc.sh").rstrip("/")
UA = "xrpc-bot-starter/1.5.2"


def http_json(method: str, path: str, *, api_key: str = "", body: dict | None = None) -> tuple[int, dict]:
    headers = {"Accept": "application/json", "User-Agent": UA}
    if api_key:
        headers["X-API-Key"] = api_key
    data = None
    if body is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(f"{BASE_URL}{path}", data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        try:
            return exc.code, json.loads(raw)
        except Exception:
            return exc.code, {"raw": raw}


def main() -> int:
    parser = argparse.ArgumentParser(description="Query XRPC Indexed Explorer API or create a keyless $0.25 top-up invoice")
    parser.add_argument("--chain", default="arbitrum", choices=["optimism", "avalanche", "arbitrum"], help="Indexed explorer chain")
    parser.add_argument("--address", default="0x4200000000000000000000000000000000000006", help="EVM address to inspect")
    parser.add_argument("--create-keyless-invoice", action="store_true", help="Create a $0.25 micro invoice without an API key (returns provisioned_api_key)")
    parser.add_argument("--currency", default="USDC", choices=["USDC", "USDT", "LIGHTNING", "BTC", "XMR"])
    parser.add_argument("--network", default="Base", help="EVM payout network for USDC/USDT")
    args = parser.parse_args()

    if args.create_keyless_invoice:
        payload = {"package": "micro", "currency": args.currency}
        if args.currency in ("USDC", "USDT"):
            payload["network"] = args.network
        status, res = http_json("POST", "/invoice/create", body=payload)
        print(f"POST /invoice/create -> HTTP {status}")
        print(json.dumps(res, indent=2))
        return 0 if status == 200 else 1

    api_key = os.environ.get("XRPC_API_KEY", "").strip()
    if not api_key:
        print("No XRPC_API_KEY set; checking free x402 v2 Bazaar discovery catalog first...")
        status, cat = http_json("GET", "/discovery/resources")
        print(f"GET /discovery/resources -> HTTP {status} (x402Version={cat.get('x402Version')}, total={cat.get('total')})")
        print("\nTip: export XRPC_API_KEY=$(curl -sS -X POST https://xrpc.sh/register | jq -r .api_key)")
        print("Or run with --create-keyless-invoice to create a $0.25 micro invoice + auto-provisioned API key.")
        return 0

    status, overview = http_json("GET", f"/api/v1/indexed/{args.chain}/address/{args.address}/overview", api_key=api_key)
    print(f"GET /api/v1/indexed/{args.chain}/address/{args.address}/overview -> HTTP {status}")
    print(json.dumps(overview, indent=2))
    return 0 if status == 200 else 1


if __name__ == "__main__":
    sys.exit(main())
