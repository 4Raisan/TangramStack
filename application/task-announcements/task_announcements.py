from collections import deque


class Announcements:
    def __init__(self, capacity=8):
        if type(capacity) is not int or capacity < 1:
            raise ValueError('Expected a positive capacity')
        self.pending = deque(maxlen=capacity)
        self.last = None

    def offer(self, task, state, text):
        key = (task, state)
        if key == self.last or any(pair == key for pair, _ in self.pending):
            return False
        self.pending.append((key, text))
        return True

    def take(self, current):
        while self.pending:
            key, text = self.pending.popleft()
            if key[0] == current:
                self.last = key
                return text
        return None

    def clear(self):
        self.pending.clear()
        self.last = None
