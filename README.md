# `xrpc-bot-starter`

Zero-dependency starter scripts for **on-chain trading bots, security scanners, indexed explorer queries, and autonomous AI agents** powered by **[xrpc.sh](https://xrpc.sh)** (mirror: **[xrpc.cl](https://xrpc.cl)**) — zero-KYC multi-chain RPC across 15 networks with **250,000 free welcome credits** (no email required), **24 MCP tools (`xrpc-mcp@1.5.2`)**, **3 live Blockscout explorers**, and **`x402 v2` Bazaar discovery**.

## Quickstart (30 seconds)

Provision a free API key in one command (zero KYC, zero email):

```bash
curl -sS -X POST "https://xrpc.sh/register?ref=github_bot_starter"
export XRPC_API_KEY="xcorp_rpc_..."
```

Or create a **1-step keyless `$0.25` Micro invoice** (returns `provisioned_api_key` activated automatically upon payment):

```bash
curl -sS -X POST "https://xrpc.sh/invoice/create" \
  -H "Content-Type: application/json" \
  -d '{"package":"micro","currency":"USDC","network":"Base"}'
```

## Scripts Included

| Script | Runtime | Purpose | Cost |
| :--- | :--- | :--- | :--- |
| [`01_honeypot_scanner.py`](01_honeypot_scanner.py) | Python 3.8+ (stdlib) | Block-pinned DEX V2 `buy -> approve -> sell` honeypot & tax % scanner + bytecode flags + OFAC screening | `100` credits/check |
| [`02_gas_and_antimev_tx.py`](02_gas_and_antimev_tx.py) | Python 3.8+ (stdlib) | Live Smart Gas Oracle (`eth`, `base`, `arbitrum`, `optimism`, `bsc`, `polygon`, `avalanche`, `btc`) + optional pre-sign simulation & Anti-MEV broadcast | Gas Oracle: **Free (`0` cr)** · `/simulate`: `50` cr · `/tx/protect`: `25`/`75` cr |
| [`03_agent_mcp_l402_x402.mjs`](03_agent_mcp_l402_x402.mjs) | Node 18+ (stdlib) | Remote Streamable HTTP MCP client (`24` tools) + **`x402 v2` Bazaar discovery (`/discovery/resources`)** + `$0.25` `micro` requirements | Free discovery |
| [`04_indexed_explorer_and_keyless_topup.py`](04_indexed_explorer_and_keyless_topup.py) | Python 3.8+ (stdlib) | Query Indexed Multichain Explorer API (`optimism`, `avalanche`, `arbitrum`) or create a 1-step keyless `$0.25` top-up invoice (`provisioned_api_key`) | `15` cr overview / free invoice |

## Run Examples

```bash
# 1. Scan an ERC-20 token for honeypot / hidden taxes (BSC USDT example)
python3 01_honeypot_scanner.py --network bsc --token 0x55d398326f99059ff775485246999027b3197955

# 2. Check free real-time sub-gwei gas tiers (no API key required)
python3 02_gas_and_antimev_tx.py --network eth
python3 02_gas_and_antimev_tx.py --network base
python3 02_gas_and_antimev_tx.py --network btc

# 3. Call the official MCP server (24 tools) & inspect x402 v2 Bazaar discovery
node 03_agent_mcp_l402_x402.mjs

# 4. Query Indexed Explorer API (Optimism / Avalanche / Arbitrum) or generate a keyless $0.25 invoice
python3 04_indexed_explorer_and_keyless_topup.py --chain arbitrum --address 0x4200000000000000000000000000000000000006
python3 04_indexed_explorer_and_keyless_topup.py --create-keyless-invoice --currency USDC --network Base
```

## Live Block Explorers & Discovery

- **Free Visual Explorers:** [scan.xrpc.sh](https://scan.xrpc.sh) (Optimism) · [scan-avax.xrpc.sh](https://scan-avax.xrpc.sh) (Avalanche C-Chain) · [scan-arb.xrpc.sh](https://scan-arb.xrpc.sh) (Arbitrum One)
- **Official MCP Server (`v1.5.2`, 24 tools):** `https://xrpc.sh/mcp` · `npx -y xrpc-mcp` · Official MCP Registry `sh.xrpc/mcp`
- **x402 v2 Bazaar Catalog:** [https://xrpc.sh/discovery/resources](https://xrpc.sh/discovery/resources)
- **Agent Onboarding Skill:** [https://xrpc.sh/skill.md](https://xrpc.sh/skill.md)
- **Portal & Dashboard:** [https://xrpc.sh](https://xrpc.sh) · [https://xrpc.sh/dashboard/](https://xrpc.sh/dashboard/)

## License

MIT
