#!/usr/bin/env node
/**
 * Zero-dependency MCP Streamable HTTP + x402 v2 Bazaar / L402 discovery demo for xrpc.sh (v1.5.2).
 * Works on Node 18+ with built-in fetch (read-only by default — zero credits consumed).
 */

const BASE_URL = (process.env.XRPC_BASE_URL || "https://xrpc.sh").replace(/\/+$/, "");
const API_KEY = process.env.XRPC_API_KEY || "";

async function mcpCall(method, params = {}, id = 1) {
  const headers = {
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
    "User-Agent": "xrpc-bot-starter/1.5.2",
  };
  if (API_KEY) headers["X-API-Key"] = API_KEY;

  const res = await fetch(`${BASE_URL}/mcp`, {
    method: "POST",
    headers,
    body: JSON.stringify({ jsonrpc: "2.0", id, method, params }),
  });
  if (!res.ok) throw new Error(`MCP HTTP ${res.status}`);
  return res.json();
}

async function main() {
  console.log(`=== 1. MCP tools/list (${BASE_URL}/mcp) ===`);
  const listRes = await mcpCall("tools/list", {}, 1);
  const tools = listRes?.result?.tools || [];
  console.log(`Tools available: ${tools.length}`);
  console.log(tools.map((t) => `  - ${t.name}`).join("\n"));

  console.log("\n=== 2. MCP tools/call: xrpc_gas_oracle (base, 0 credits) ===");
  const gasRes = await mcpCall("tools/call", {
    name: "xrpc_gas_oracle",
    arguments: { network: "base" },
  }, 2);
  console.log(gasRes?.result?.content?.[0]?.text || JSON.stringify(gasRes, null, 2));

  console.log("\n=== 3. x402 v2 Bazaar Discovery Catalog (/discovery/resources) ===");
  const bazaarRes = await fetch(`${BASE_URL}/discovery/resources`, {
    headers: { Accept: "application/json", "User-Agent": "xrpc-bot-starter/1.5.2" },
  });
  const bazaar = await bazaarRes.json();
  console.log(`HTTP ${bazaarRes.status} | x402Version=${bazaar.x402Version} | resources=${bazaar.total}`);
  for (const item of (bazaar.items || []).slice(0, 5)) {
    const label = item.type === "mcp" ? `mcp:${item.extensions?.bazaar?.info?.input?.toolName}` : item.resource;
    console.log(`  - [${item.type}] ${label}`);
  }

  console.log("\n=== 4. Base USDC x402 v2 & v1 Requirements ($0.25 micro pack) ===");
  const x402Res = await fetch(`${BASE_URL}/pay/x402/requirements?package=micro`, {
    headers: { Accept: "application/json", "User-Agent": "xrpc-bot-starter/1.5.2" },
  });
  const hasV2 = Boolean(x402Res.headers.get("payment-required"));
  console.log(`HTTP ${x402Res.status} | PAYMENT-REQUIRED (v2) header present: ${hasV2}`);
  console.log(JSON.stringify(await x402Res.json(), null, 2));

  console.log("\nNext steps (zero KYC, zero email):");
  console.log(`  Free 250k key:        curl -sS -X POST "${BASE_URL}/register?ref=github_bot_starter"`);
  console.log(`  Keyless $0.25 invoice: curl -sS -X POST "${BASE_URL}/invoice/create" -H "Content-Type: application/json" -d '{"package":"micro","currency":"USDC","network":"Base"}'`);
}

main().catch((err) => {
  console.error("Error:", err.message);
  process.exit(1);
});
