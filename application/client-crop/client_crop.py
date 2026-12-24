def crop_box(window, client, image_size):
    x, y, right, bottom = window
    left, top, end_x, end_y = client
    if (right - x, bottom - y) != tuple(image_size):
        raise ValueError("Window size differs from the captured frame")
    if not (x <= left < end_x <= right and y <= top < end_y <= bottom):
        raise ValueError("Client area lies outside the window")
    return left - x, top - y, end_x - x, end_y - y
