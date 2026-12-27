<h1><img src="assets/banner.svg" width="100%" alt="Resolver Comparison"></h1>

Shuffle repeated DNS measurements and rank by failure count before median latency.

![Resolvers → Trials → Results → Ranking](assets/architecture.svg)

## Use in your project

Copy [resolver_comparison.py](resolver_comparison.py) into your project. Supply a measurement callback returning milliseconds for each configured resolver and domain. Set timeouts in the callback. A failed measurement counts against reliability. Median latency breaks ties. The example uses simulated timings.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import resolver_comparison as api

timings = {'fast': iter([1, None]), 'stable': iter([8, 12]), 'offline': iter([None, None])}
rows = api.compare(timings, ['example.org'], lambda samples, domain: next(samples), rounds=2)
assert [row['name'] for row in rows] == ['stable', 'fast', 'offline']
assert rows[0]['median_ms'] == 10
assert rows[-1]['failures'] == 2 and rows[-1]['median_ms'] is None
print('Passed')
```

## Source

Adapted from [NetCroc · src/netcroc/dns.py line 86](https://github.com/4Raisan/NetCroc/blob/64f2253805123c94abc9a3ca537cec261f15caba/src/netcroc/dns.py#L86) by Rashen Anupama (4Raisan). Inventory T194 · [MIT license](../../LICENSE).
