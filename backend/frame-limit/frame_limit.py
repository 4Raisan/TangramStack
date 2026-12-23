class FrameLimit:
    def __init__(self, maximum):
        if not isinstance(maximum, int) or maximum < 1:
            raise ValueError('Expected a positive byte limit')
        self.maximum = maximum
        self.partial = 0

    def feed(self, chunk):
        for byte in chunk:
            if byte == 10:
                self.partial = 0
            else:
                self.partial += 1
                if self.partial > self.maximum:
                    raise ValueError('Frame too large')
        return self.partial
