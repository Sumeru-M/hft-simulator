import numpy as np
from order_book import OrderBook
from latency import simulate_latency

class Simulator:
    def __init__(self, spread=1.0, volatility=0.01, steps=100, latency=50):
        self.spread = spread
        self.volatility = volatility
        self.steps = steps
        self.latency = latency
        self.book = OrderBook()

    def run(self):
        prices = []
        mid_price = 100.0

        for _ in range(self.steps):
            # price movement
            shock = np.random.normal(0, self.volatility)
            mid_price *= np.exp(shock)

            bid = mid_price - self.spread / 2
            ask = mid_price + self.spread / 2

            simulate_latency(self.latency)

            self.book.add_bid(bid)
            self.book.add_ask(ask)

            price = self.book.mid_price() or mid_price
            prices.append(price)

        return prices