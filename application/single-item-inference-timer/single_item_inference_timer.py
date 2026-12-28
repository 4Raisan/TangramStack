from statistics import median
from time import perf_counter


def time_prediction(predict, item, warmup=3, repeats=10, clock=perf_counter):
    if warmup < 0 or repeats < 1:
        raise ValueError('Expected nonnegative warmup and positive repeats')
    for _ in range(warmup):
        predict([item])
    samples = []
    for _ in range(repeats):
        start = clock()
        predict([item])
        samples.append(clock() - start)
    return dict(seconds=samples, median_seconds=median(samples),
                min_seconds=min(samples), max_seconds=max(samples))
