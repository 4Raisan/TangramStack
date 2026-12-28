class InputDisplay:
    def __init__(self, width=20):
        if type(width) is not int or width < 1:
            raise ValueError('Expected a positive character count')
        self.width = width
        self.value = ''

    @property
    def display(self):
        return self.value[-self.width:]

    def append(self, text):
        self.value += text
        return self.display

    def backspace(self):
        self.value = self.value[:-1]
        return self.display

    def clear(self):
        self.value = ''
        return self.display
