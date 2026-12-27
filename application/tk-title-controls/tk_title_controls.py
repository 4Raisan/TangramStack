from tkinter import ttk


def add_title_controls(header, *, close, minimize, tray, bind_drag, drag_widgets=(),
                       button_factory=ttk.Button):
    close_button = button_factory(header, text='×', width=3, command=close)
    minimize_button = button_factory(header, text='—', width=3, command=minimize)
    tray_button = button_factory(header, text='To tray', command=tray)
    close_button.pack(side='right')
    minimize_button.pack(side='right')
    tray_button.pack(side='right', padx=8)
    for widget in (header, *drag_widgets):
        bind_drag(widget)
    return close_button, minimize_button, tray_button
