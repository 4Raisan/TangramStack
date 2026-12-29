<h1><img src="assets/banner.svg" width="100%" alt="Persistent Alert Cooldown"></h1>

Consult delivery history before repeating an alert for the same recipient and product.

![Delivery → History → Cooldown → Next send](assets/architecture.svg)

## Use in your project

Copy [alert_cooldown.py](alert_cooldown.py) into your project. Use a SQLite connection in a single delivery worker. Call record only after confirmed delivery and commit the transaction. Pass integer UTC seconds. Concurrent workers need an external claim mechanism.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import alert_cooldown as api

import sqlite3
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / 'history.db'
    db = sqlite3.connect(path)
    with db:
        api.Cooldown(db).record('r', 'book', 10)
    db.close()
    db = sqlite3.connect(path)
    alerts = api.Cooldown(db)
    assert not alerts.ready('r', 'book', 14, 5)
    assert alerts.ready('r', 'book', 15, 5)
    assert alerts.ready('s', 'book', 14, 5)
    db.close()
print('Passed')
```

## Source

Adapted from Steama · `backend/src/jobs/cronJob.js` line 154 by Rashen Anupama (4Raisan). Inventory T279 · [MIT license](../../LICENSE).
