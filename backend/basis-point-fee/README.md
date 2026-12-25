<h1><img src="assets/banner.svg" width="100%" alt="Basis Point Fee Calculator"></h1>

Calculate platform fees from integer cents and round once.

![Amount → Rate → Product → Fee](assets/architecture.svg)

## Use in your project

Copy [basis_point_fee.py](basis_point_fee.py) into your project. Use nonnegative integer minor units. A rate of 250 means 2.5 percent. This rounds each charge once. Refunds and currencies with other rounding rules need a separate policy.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import basis_point_fee as api

assert api.fee(100, 250) == 3
assert api.fee(99, 250) == 2
assert api.fee(10**18, 10000) == 10**18
assert api.fee(0, 2000) == 0
print('Passed')
```

## Source

Adapted from [Sprinkle · src/lib/utils.ts line 17](https://github.com/4Raisan/Sprinkle/blob/46decd97a0d163bc147eaf8f6d288a10ad9462af/src/lib/utils.ts#L17) by Rashen Anupama (4Raisan). Inventory T113 · [MIT license](../../LICENSE).
