def build_keypad(parent, rows, on_key, button_factory=None):
    if button_factory is None:
        from tkinter.ttk import Button

        button_factory = Button
    buttons = []
    for row, labels in enumerate(rows):
        for column, label in enumerate(labels):
            if label is None:
                continue
            button = button_factory(parent, text=label, command=lambda key=label: on_key(key))
            button.grid(row=row, column=column, sticky='nsew')
            buttons.append(button)
    return buttons
