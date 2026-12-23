class Rates:
    def __init__(self):
        self.previous = {}
        self.at = None

    def sample(self, counters, now):
        elapsed = 0 if self.at is None else now - self.at
        rates = {}
        for key, (down, up) in counters.items():
            if key in self.previous and elapsed > 0:
                old_down, old_up = self.previous[key]
                delta = down - old_down, up - old_up
                rates[key] = (0, 0) if min(delta) < 0 else tuple(n / elapsed for n in delta)
        self.previous = {key: tuple(pair) for key, pair in counters.items()}
        self.at = now
        return rates
