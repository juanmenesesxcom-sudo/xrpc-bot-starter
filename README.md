# `xrpc-bot-starter`

Zero-dependency starter scripts for **on-chain trading bots, security scanners, and autonomous AI agents** powered by **[xrpc.sh](https://xrpc.sh)** (mirror: **[xrpc.cl](https://xrpc.cl)**) — zero-KYC multi-chain RPC across 15 networks with **250,000 free welcome credits** (no email required).

## Quickstart (30 seconds)

Provision a free API key in one command (zero KYC, zero email):

```bash
curl -sS -X POST "https://xrpc.sh/register?ref=github_bot_starter"
export XRPC_API_KEY="xcorp_rpc_..."
```

## Scripts Included

| Script | Runtime | Purpose | Cost |
| :--- | :--- | :--- | :--- |
| [`01_honeypot_scanner.py`](01_honeypot_scanner.py) | Python 3.8+ (stdlib) | Block-pinned DEX V2 `buy -> approve -> sell` honeypot & tax % scanner + bytecode flags + OFAC screening | `100` credits/check |
| [`02_gas_and_antimev_tx.py`](02_gas_and_antimev_tx.py) | Python 3.8+ (stdlib) | Live Smart Gas Oracle (`eth`, `base`, `arbitrum`, `optimism`, `bsc`, `polygon`, `avalanche`, `btc`) + optional pre-sign simulation & Anti-MEV broadcast | Gas Oracle: **Free (`0` cr)** · `/simulate`: `50` cr · `/tx/protect`: `25`/`75` cr |
| [`03_agent_mcp_l402_x402.mjs`](03_agent_mcp_l402_x402.mjs) | Node 18+ (stdlib) | Remote Streamable HTTP MCP client (`tools/list`, `tools/call`) + `x402` Base USDC & `L402` Lightning payment requirement checks | Free discovery |

## Run Examples

```bash
# 1. Scan an ERC-20 token for honeypot / hidden taxes (BSC USDT example)
python3 01_honeypot_scanner.py --network bsc --token 0x55d398326f99059ff775485246999027b3197955

# 2. Check free real-time sub-gwei gas tiers (no API key required)
python3 02_gas_and_antimev_tx.py --network eth
python3 02_gas_and_antimev_tx.py --network base
python3 02_gas_and_antimev_tx.py --network btc

# 3. Call the official MCP server (21 tools) & inspect x402/L402 rails
node 03_agent_mcp_l402_x402.mjs
```

## Connect Claude Code, Cursor, Codex or Windsurf via MCP

```json
{
  "mcpServers": {
    "xrpc": {
      "url": "https://xrpc.sh/mcp"
    }
  }
}
```

Or run locally via stdio: `npx -y xrpc-mcp` ([npm](https://www.npmjs.com/package/xrpc-mcp) · Official MCP Registry ID: `sh.xrpc/mcp`).

## Documentation & Pricing

- Full single-shot LLM docs: [`https://xrpc.sh/llms-full.txt`](https://xrpc.sh/llms-full.txt)
- Agent onboarding skill: [`https://xrpc.sh/skill.md`](https://xrpc.sh/skill.md)
- OpenAPI 3.x: [`https://xrpc.sh/openapi.json`](https://xrpc.sh/openapi.json)
- Non-expiring prepaid packs (USDC, USDT, Lightning `L402`, Base USDC `x402`, BTC, XMR): **Starter `$2` / 1M** · **Pro `$15` / 10M** · **Whale `$50` / 50M**

## License

MIT
