"""
# HFT Simulator (Order Book + Latency)

## Concepts Explained

- Order Book: Stores buy (bids) and sell (asks) orders.
- Bid: Highest price a buyer is willing to pay.
- Ask: Lowest price a seller is willing to accept.
- Spread: Difference between bid and ask.
- Mid Price: Average of best bid and best ask.
- Latency: Delay between placing and executing orders.
- Volatility: Randomness in price movement.
- Market Making: Continuously placing buy/sell orders to profit from spread.

## What this project does

Simulates a simplified high-frequency trading environment where:
- Prices evolve randomly (like real markets)
- A basic order book collects bids/asks
- Latency delays order placement
- Market maker quotes around price using spread

The output is a price series visualized using Streamlit.
"""