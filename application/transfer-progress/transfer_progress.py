class Progress:
    def __init__(self, sizes):
        self.sizes = dict(sizes)
        self.received = dict.fromkeys(sizes, 0)

    def update(self, stream, received, *, total=None, finished=False):
        if stream not in self.sizes:
            raise KeyError(stream)
        size = received if finished else total if total is not None else self.sizes[stream]
        if received < 0 or (size is not None and received > size):
            raise ValueError('Invalid byte count')
        self.sizes[stream] = size
        self.received[stream] = received
        sizes = self.sizes.values()
        return sum(self.received.values()), None if None in sizes else sum(sizes)
