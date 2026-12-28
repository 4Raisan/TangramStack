def connect_stepper(display, initial=1, minimum=1):
    if type(initial) is not int or type(minimum) is not int or initial < minimum:
        raise ValueError('Expected an integer initial value at or above the floor')
    value = initial
    display.set(value)

    def change(delta):
        nonlocal value
        value = max(minimum, value + delta)
        display.set(value)
        return value

    return lambda: change(-1), lambda: change(1)
