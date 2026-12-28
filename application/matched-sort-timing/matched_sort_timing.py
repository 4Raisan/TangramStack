from statistics import median
from time import perf_counter_ns


def compare_sorts(values, algorithms, warmup=2, repeats=5, clock=perf_counter_ns):
    if warmup < 0 or repeats < 1:
        raise ValueError('Expected nonnegative warmup and positive repeats')
    original = list(values)
    expected = sorted(original)
    timings = {name: [] for name in algorithms}
    for run in range(warmup + repeats):
        for name, sort in algorithms.items():
            working = original.copy()
            if run < warmup:
                sort(working)
            else:
                start = clock()
                sort(working)
                timings[name].append(clock() - start)
            if working != expected:
                raise ValueError(f'{name} changed the values or left them out of order')
    return {name: dict(samples_ns=samples, median_ns=median(samples))
            for name, samples in timings.items()}
