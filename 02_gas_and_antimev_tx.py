#!/usr/bin/env python3
"""Zero-dependency Smart Gas Oracle (free) + optional Anti-MEV broadcast via xrpc.sh.

Examples:
    # Free gas oracle (no API key required)
    python3 02_gas_and_antimev_tx.py --network eth
    python3 02_gas_and_antimev_tx.py --network btc

    # Optional Anti-MEV protected broadcast (requires XRPC_API_KEY)
    export XRPC_API_KEY="xcorp_rpc_..."
    python3 02_gas_and_antimev_tx.py --network eth --raw-tx 0x02f8...
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.request

BASE_URL = os.environ.get("XRPC_BASE_URL", "https://xrpc.sh").rstrip("/")
GAS_NETWORKS = ("eth", "base", "arbitrum", "optimism", "polygon", "bsc", "avalanche", "sepolia", "btc")


def request_json(method: str, url: str, payload: dict | None = None, api_key: str = "") -> tuple[int, dict]:
    headers = {"Accept": "application/json", "User-Agent": "xrpc-bot-starter/1.0"}
    data = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(payload).encode("utf-8")
    if api_key:
        headers["X-API-Key"] = api_key
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        try:
            return exc.code, json.loads(body)
        except json.JSONDecodeError:
            return exc.code, {"error": body}


def main() -> int:
    parser = argparse.ArgumentParser(description="Query free xrpc.sh Gas Oracle and optionally send Anti-MEV tx")
    parser.add_argument("--network", default="eth", choices=GAS_NETWORKS)
    parser.add_argument("--raw-tx", default="", help="Optional 0x-prefixed signed tx to send via POST /tx/protect")
    args = parser.parse_args()

    st, oracle = request_json("GET", f"{BASE_URL}/gas/oracle/{args.network}")
    print(f"=== GAS ORACLE ({args.network}) — HTTP {st} ===")
    print(json.dumps(oracle, indent=2))
    if st != 200:
        return 1

    if not args.raw_tx:
        return 0

    api_key = os.environ.get("XRPC_API_KEY", "").strip()
    if not api_key:
        print(
            "\nXRPC_API_KEY required for POST /tx/protect. Get 250,000 free credits:\n"
            f'  curl -sS -X POST "{BASE_URL}/register?ref=github_bot_starter"',
            file=sys.stderr,
        )
        return 1

    st_tx, tx_res = request_json(
        "POST",
        f"{BASE_URL}/tx/protect",
        payload={"network": args.network, "raw_tx": args.raw_tx},
        api_key=api_key,
    )
    print(f"\n=== ANTI-MEV BROADCAST ({args.network}) — HTTP {st_tx} ===")
    print(json.dumps(tx_res, indent=2))
    return 0 if st_tx == 200 else 1


if __name__ == "__main__":
    raise SystemExit(main())
