# Intraday 0DTE Dealer Gamma & Flow Check

Paste into Claude, ChatGPT, or Cursor during the session:

```text
Check intraday 0DTE positioning on SPY, SPX, and QQQ using Tradytics MCP:

1. Call get_dealer_positioning for SPY, SPX, and QQQ with dte=0 for same-day exposure. Report call wall, put wall, gamma flip and net gamma when available.
2. Call get_volatility for expected daily range and IV vs realized context.
3. Call get_flow_summary and get_options_flow for SPY and QQQ to see whether intraday call/put net flow agrees with the direction of the latest technical signals from get_stock_data.

Present one side-by-side table for SPY, SPX, and QQQ, then note key inflection levels to watch.
```
