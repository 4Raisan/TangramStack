def show_result(parent, severity, title, message, dialogs=None):
    if severity not in ('info', 'warning', 'error'):
        raise ValueError('Unknown message severity')
    if dialogs is None:
        from tkinter import messagebox

        dialogs = messagebox
    method = getattr(dialogs, 'show' + severity)
    return method(title, message, parent=parent)
