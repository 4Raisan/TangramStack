def close_window(close_to_tray, tray_ready, *, hide, quit):
    if close_to_tray and tray_ready:
        return hide()
    return quit()
