<h1><img src="assets/banner.svg" width="100%" alt="Automatic Provider Assignment"></h1>

Select the least busy eligible provider for an open booking.

![Booking → Candidates → Calendar → Selection](assets/architecture.svg)

## Use in your project

Copy [provider_assignment.py](provider_assignment.py) into your project. Pass candidate dictionaries, UTC instants and a workload count per candidate. Busy intervals use half-open boundaries. Ties follow input order. Recheck availability when reserving the slot inside a transaction.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import provider_assignment as api

base = dict(available=True, skills=['repair'], areas=['east'], busy=[], workload=3)
people = [dict(base, id='a'), dict(base, id='b', busy=[(8, 10)], workload=1)]
assert api.choose(people, 'repair', 'east', 10, 11) == 'b'
assert api.choose(people, 'repair', 'east', 9, 11) == 'a'
assert api.choose(people, 'repair', 'west', 10, 11) is None
print('Passed')
```

## Source

Adapted from [Luxora · backend/src/services/scheduling.js line 153](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/services/scheduling.js#L153) by Rashen Anupama (4Raisan). Inventory T253 · [MIT license](../../LICENSE).
