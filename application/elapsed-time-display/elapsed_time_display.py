from time import perf_counter


def time_action(action, clock=perf_counter):
    start = clock()
    result = action()
    elapsed = clock() - start
    return result, f'{elapsed:.2f} s'
