class MaximizeToggle:
    def __init__(self, window, work_area, place, button=None):
        self.window = window
        self.work_area = work_area
        self.place = place
        self.button = button
        self.restore_geometry = None

    def toggle(self):
        if self.restore_geometry is None:
            left, top, right, bottom = self.work_area(self.window)
            if left >= right or top >= bottom:
                raise ValueError('Work area must have a positive size')
            previous = self.window.geometry()
            self.place(self.window, (right - left, bottom - top), (left, top))
            self.restore_geometry = previous
        else:
            self.window.geometry(self.restore_geometry)
            self.restore_geometry = None
        maximized = self.restore_geometry is not None
        if self.button is not None:
            self.button.configure(text='❐' if maximized else '□')
        return maximized
