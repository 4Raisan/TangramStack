from collections import deque
from copy import deepcopy


class History:
    def __init__(self, state, limit=30):
        if limit < 1:
            raise ValueError('Positive capacity required')
        self.state = deepcopy(state)
        self.past = deque(maxlen=limit)
        self.future = deque(maxlen=limit)

    def commit(self, state):
        self.past.append(deepcopy(self.state))
        self.state = deepcopy(state)
        self.future.clear()

    def step(self, *, redo=False):
        source, target = (self.future, self.past) if redo else (self.past, self.future)
        if source:
            target.append(deepcopy(self.state))
            self.state = source.pop()
        return deepcopy(self.state)
