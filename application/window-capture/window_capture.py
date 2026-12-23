def capture(handle, available, providers):
    for name, read_window in providers:
        if not handle or not available(handle):
            raise RuntimeError('Window unavailable or minimized')
        frame = read_window(handle)
        if frame is not None:
            return frame, name
    raise RuntimeError('No window capture provider succeeded')
