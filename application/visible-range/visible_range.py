def select(order, anchor, target, *, cancelled=False):
    if cancelled or target not in order:
        return None, []
    stop = order.index(target)
    start = order.index(anchor) if anchor in order else stop
    return order[start], order[min(start, stop):max(start, stop) + 1]
