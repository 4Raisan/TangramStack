def entrance(time, index, duration, stagger=0.15, distance=30):
    if duration <= 0 or index < 0 or stagger < 0:
        raise ValueError('Invalid timing')
    progress = min(1, max(0, (time - index * stagger) / duration))
    return progress, distance * (1 - progress) ** 3
