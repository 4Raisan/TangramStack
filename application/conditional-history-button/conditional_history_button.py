def connect_history(button, ready, action):
    def invoke():
        if ready():
            return action()
        refresh()

    def refresh():
        button.configure(state='normal' if ready() else 'disabled')

    button.configure(command=invoke)
    refresh()
    return refresh
