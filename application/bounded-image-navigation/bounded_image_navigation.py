class ImageNavigation:
    def __init__(self, images):
        self.images = tuple(images)
        self.index = 0

    @property
    def current(self):
        return self.images[self.index] if self.images else None

    @property
    def can_go_back(self):
        return self.index > 0

    @property
    def can_go_forward(self):
        return self.index + 1 < len(self.images)

    def move(self, direction):
        if direction not in (-1, 1):
            raise ValueError('Expected direction -1 or 1')
        if self.images:
            self.index = min(len(self.images) - 1, max(0, self.index + direction))
        return self.current
