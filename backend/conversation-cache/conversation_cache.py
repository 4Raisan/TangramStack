from collections import OrderedDict
from copy import deepcopy


class History:
    def __init__(self, capacity):
        if capacity < 1:
            raise ValueError('Expected positive capacity')
        self.capacity = capacity
        self.items = OrderedDict()

    def save(self, key, messages):
        if not key:
            raise ValueError('Missing response ID')
        self.items[key] = deepcopy(list(messages))
        self.items.move_to_end(key)
        if len(self.items) > self.capacity:
            self.items.popitem(last=False)

    def get(self, key):
        return deepcopy(self.items.get(key))
