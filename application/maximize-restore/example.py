import maximize_restore as api

class Window:
    value = '800x500+40+90'

    def geometry(self, value=None):
        if value is not None:
            self.value = value
        return self.value


class Button:
    def configure(self, **values):
        self.values = values


window, button = Window(), Button()
placements = []
def place(target, size, point):
    placements.append((target, size, point))
    target.geometry('1920x1040+0+40')

toggle = api.MaximizeToggle(window, lambda _: (0, 40, 1920, 1080), place, button)
assert toggle.toggle()
assert placements == [(window, (1920, 1040), (0, 40))]
assert button.values == {'text': '❐'}
assert not toggle.toggle()
assert window.geometry() == '800x500+40+90'
assert button.values == {'text': '□'}
print('Passed')
