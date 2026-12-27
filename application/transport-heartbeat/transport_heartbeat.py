from threading import Lock
from time import monotonic


class Heartbeat:
    def __init__(self, clock=monotonic):
        self.clock = clock
        self.lock = Lock()
        self.last = clock()

    def beat(self):
        with self.lock:
            self.last = self.clock()

    def silent_for(self):
        with self.lock:
            return self.clock() - self.last
