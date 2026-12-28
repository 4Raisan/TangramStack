class Placeholder:
    def __init__(self, entry, hint, color='gray'):
        self.entry = entry
        self.hint = hint
        self.hint_color = color
        self.text_color = entry.cget('foreground')
        self.showing_hint = False
        entry.bind('<FocusIn>', self.on_focus, add='+')
        entry.bind('<FocusOut>', self.on_blur, add='+')
        self.on_blur()

    def on_focus(self, event=None):
        if self.showing_hint:
            self.entry.delete(0, 'end')
            self.entry.configure(foreground=self.text_color)
            self.showing_hint = False

    def on_blur(self, event=None):
        if not self.entry.get():
            self.entry.insert(0, self.hint)
            self.entry.configure(foreground=self.hint_color)
            self.showing_hint = True

    def value(self):
        return '' if self.showing_hint else self.entry.get()
