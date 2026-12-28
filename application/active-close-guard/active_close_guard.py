def request_close(cancel, busy, save, close, notify):
    cancel()
    if busy():
        notify('Finish or stop active work before closing.')
        return False
    save()
    close()
    return True
