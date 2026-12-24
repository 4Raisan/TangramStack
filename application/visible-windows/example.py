import visible_windows as api

item = api.Window(10, 1, "Meeting")
others = [api.Window(20, 2, "Other"), api.Window(30, 1, "Panel", tool=True),
          api.Window(40, 1, "Hidden", visible=False)]
assert list(api.candidates([*others, item, item], [1])) == [item]
assert not list(api.candidates([item], []))
print('Passed')
