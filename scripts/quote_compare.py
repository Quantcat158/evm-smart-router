#!/usr/bin/env python3
"""Read-only multi-chain Uniswap V3 spot price inspector (stdlib only)."""

from __future__ import annotations

import json
import urllib.request

SLOT0_SELECTOR = "0x3850c7bd"
Q192 = float(1 << 192)

# Standard canonical Uniswap V3 0.05% WETH/USDC pools (token0=USDC(6), token1=WETH(18))
POOLS = [
    ("Ethereum", "https://ethereum-rpc.publicnode.com", "0x88e6A0c2dDD26FEEb64F039a2c41296FcB3f5640"),
    ("Polygon", "https://polygon-bor-rpc.publicnode.com", "0xa4d8c89f0c20efbe54cba9e7e7a7e509056228d9"),
    ("Arbitrum", "https://arbitrum-one-rpc.publicnode.com", "0xC6962004f452bE9203591991D15f6b388e09E8D0"),
]


def fetch_slot0_sqrt(rpc_url: str, pool: str) -> int:
    payload = json.dumps({
        "jsonrpc": "2.0",
        "id": 1,
        "method": "eth_call",
        "params": [{"to": pool, "data": SLOT0_SELECTOR}, "latest"],
    }).encode("utf-8")
    req = urllib.request.Request(rpc_url, data=payload, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    raw = bytes.fromhex(data["result"][2:])
    return int.from_bytes(raw[:32], "big")


def main() -> None:
    for chain, rpc_url, pool in POOLS:
        sqrt_x96 = fetch_slot0_sqrt(rpc_url, pool)
        ratio = (sqrt_x96 ** 2) / Q192
        eth_usd = (10**12) / ratio if chain != "Arbitrum" else ratio * (10**12)
        print(f"{chain:10s} pool={pool[:10]}.. spot_eth_usd=${eth_usd:,.2f}")


if __name__ == "__main__":
    main()
