from collections import deque
from copy import deepcopy
from threading import Lock
from time import time


class Activity:
    def __init__(self, capacity):
        if capacity < 1:
            raise ValueError('Positive capacity required')
        self.entries = deque(maxlen=capacity)
        self.lock = Lock()
        self.sequence = 0

    def record(self, entry):
        item = deepcopy(entry)
        with self.lock:
            self.sequence += 1
            item.update(id=self.sequence, timestamp=time())
            self.entries.append(item)

    def snapshot(self):
        with self.lock:
            return deepcopy(list(self.entries))
