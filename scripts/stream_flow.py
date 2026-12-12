"""Stream live aggregated options orders with the official Tradytics Python client.

Usage:
    export TRADYTICS_API_KEY="tdy_..."
    python scripts/stream_flow.py --min-premium 250000
"""

from __future__ import annotations

import argparse
from tradytics import Client


def main() -> None:
    parser = argparse.ArgumentParser(description="Stream live options flow via Tradytics API.")
    parser.add_argument("--symbol", help="Optional ticker filter (e.g. NVDA)")
    parser.add_argument("--min-premium", type=int, default=250_000, help="Minimum premium in USD")
    args = parser.parse_args()

    client = Client()  # reads TRADYTICS_API_KEY
    channel = f"flow:{args.symbol.upper() if args.symbol else '*'}"
    print(f"Streaming {channel} over SSE. Press Ctrl+C to stop.")
    try:
        for event in client.subscribe(channel):
            order = event["data"]
            premium = order.get("premium_usd")
            if premium is None or premium < args.min_premium:
                continue
            print(
                f"{order['time']}  {order['symbol']:6} {order['type'].upper():4} "
                f"{order['strike']:>7} {order['expiry']}  "
                f"side={order.get('side') or '-':4}  ${premium:,.0f}"
            )
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
