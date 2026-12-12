"""Pull a quick options flow, dealer gamma, and dark pool summary via the Tradytics SDK.

Usage:
    export TRADYTICS_API_KEY="tdy_..."
    python scripts/morning_brief.py NVDA SPY
"""

from __future__ import annotations

import sys
from tradytics import Client


def fmt_usd(value: float | int | None) -> str:
    if value is None:
        return "-"
    abs_val = abs(value)
    if abs_val >= 1_000_000_000:
        return f"${value / 1_000_000_000:.2f}B"
    if abs_val >= 1_000_000:
        return f"${value / 1_000_000:.2f}M"
    if abs_val >= 1_000:
        return f"${value / 1_000:.1f}K"
    return f"${value:,.0f}"


def summarize_ticker(client: Client, symbol: str) -> None:
    print(f"\n=== {symbol} ===")

    flow = client.options.flow(symbol=symbol, limit=5)
    rows = flow.get("data") or []
    print("Recent options orders:")
    for row in rows[:5]:
        print(
            f"  {row.get('time', '')[:19]}  {str(row.get('type', '')).upper():4} "
            f"${row.get('strike', '')} exp {row.get('expiry', '')}  "
            f"side={row.get('side') or '-'}  prem={fmt_usd(row.get('premium_usd'))}"
        )

    gamma = client.options.exposure(symbol=symbol, greek="gamma")
    levels = (gamma.get("data") or {}).get("levels") or {}
    print("Dealer gamma:", " ".join(
        f"{key}={levels[key] if levels.get(key) is not None else '-'}"
        for key in ("flip", "call_wall", "put_wall")
    ))

    dp = client.darkpool.levels(symbol=symbol, window=20, limit=3)
    print("Top dark pool levels over 20 sessions:")
    for row in dp.get("data") or []:
        print(f"  ${row['price']:,.2f}  notional={fmt_usd(row['notional_usd'])}  blocks={row['prints']}")


def main() -> None:
    tickers = [arg.upper() for arg in sys.argv[1:]] or ["NVDA"]
    client = Client()  # reads TRADYTICS_API_KEY
    for ticker in tickers:
        summarize_ticker(client, ticker)


if __name__ == "__main__":
    main()
