import heapq

class OrderBook:
    def __init__(self):
        self.bids = []  # max heap
        self.asks = []  # min heap

    def add_bid(self, price):
        heapq.heappush(self.bids, -price)

    def add_ask(self, price):
        heapq.heappush(self.asks, price)

    def best_bid(self):
        return -self.bids[0] if self.bids else None

    def best_ask(self):
        return self.asks[0] if self.asks else None

    def mid_price(self):
        if self.best_bid() and self.best_ask():
            return (self.best_bid() + self.best_ask()) / 2
        return None
