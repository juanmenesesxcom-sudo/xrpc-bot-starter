#!/usr/bin/env python3
"""Zero-dependency On-Chain Anti-Honeypot & ERC-20 Tax Scanner using xrpc.sh.

Usage:
    export XRPC_API_KEY="xcorp_rpc_..."
    python3 01_honeypot_scanner.py --network bsc --token 0x55d398326f99059ff775485246999027b3197955
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.request

BASE_URL = os.environ.get("XRPC_BASE_URL", "https://xrpc.sh").rstrip("/")
SUPPORTED_NETWORKS = ("eth", "base", "arbitrum", "optimism", "polygon", "bsc", "avalanche")


def post_json(url: str, payload: dict, api_key: str) -> tuple[int, dict]:
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": "xrpc-bot-starter/1.0",
    }
    if api_key:
        headers["X-API-Key"] = api_key
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        try:
            return exc.code, json.loads(body)
        except json.JSONDecodeError:
            return exc.code, {"error": body}


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan an ERC-20 token for honeypot risks via xrpc.sh")
    parser.add_argument("--network", required=True, choices=SUPPORTED_NETWORKS)
    parser.add_argument("--token", required=True, help="0x-prefixed ERC-20 contract address")
    parser.add_argument("--buy-amount", type=float, default=0.1, help="Simulated buy size in native token (default: 0.1)")
    args = parser.parse_args()

    api_key = os.environ.get("XRPC_API_KEY", "").strip()
    if not api_key:
        print(
            "XRPC_API_KEY is not set. Provision a free key (250,000 credits, no email):\n"
            f'  curl -sS -X POST "{BASE_URL}/register?ref=github_bot_starter"',
            file=sys.stderr,
        )
        return 1

    payload = {
        "network": args.network,
        "token_address": args.token,
        "buy_amount_native": args.buy_amount,
    }
    status, data = post_json(f"{BASE_URL}/token/check", payload, api_key)
    print(f"HTTP {status} ({args.network} / {args.token})")
    print(json.dumps(data, indent=2))
    return 0 if status == 200 else 1


if __name__ == "__main__":
    raise SystemExit(main())
