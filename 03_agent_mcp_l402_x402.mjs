#!/usr/bin/env node
/**
 * Zero-dependency MCP Streamable HTTP + x402 / L402 discovery demo for xrpc.sh.
 * Works on Node 18+ with built-in fetch (read-only by default — zero credits consumed).
 */

const BASE_URL = (process.env.XRPC_BASE_URL || "https://xrpc.sh").replace(/\/+$/, "");
const API_KEY = process.env.XRPC_API_KEY || "";

async function mcpCall(method, params = {}, id = 1) {
  const headers = {
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
    "User-Agent": "xrpc-bot-starter/1.0",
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

  console.log("\n=== 3. Autonomous payment requirements: Base USDC x402 ===");
  const x402Res = await fetch(`${BASE_URL}/pay/x402/requirements?package=starter`, {
    headers: { Accept: "application/json" },
  });
  console.log(`HTTP ${x402Res.status}`);
  console.log(JSON.stringify(await x402Res.json(), null, 2));

  console.log("\nTo self-provision a free key (250k credits, no email):");
  console.log(`  curl -sS -X POST "${BASE_URL}/register?ref=github_bot_starter"`);
}

main().catch((err) => {
  console.error("Error:", err.message);
  process.exit(1);
});
