from queue import Empty


def start(root, queue, on_error, batch=100, interval=25):
    if min(batch, interval) < 1:
        raise ValueError('Positive batch and delay required')
    closed = False
    timer = None

    def poll():
        nonlocal timer
        timer = None
        for _ in range(batch):
            if closed:
                return
            try:
                task = queue.get_nowait()
            except Empty:
                break
            try:
                task()
            except Exception as error:
                on_error(error)
            finally:
                queue.task_done()
        if not closed:
            timer = root.after(interval, poll)

    def stop():
        nonlocal closed, timer
        closed = True
        if timer is not None:
            root.after_cancel(timer)
            timer = None

    timer = root.after(interval, poll)
    return stop
