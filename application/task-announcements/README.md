<h1><img src="assets/banner.svg" width="100%" alt="Task Announcement Queue"></h1>

Queue short task announcements, suppress repeats and discard stale messages.

![State change → Compare keys → Bound queue → Next message](assets/architecture.svg)

## Use in your project

Copy [task_announcements.py](task_announcements.py) into your project. Use one queue per consumer on a single event loop. Call take with the active task ID to discard messages for previous tasks. Repeated task and state pairs stay suppressed until a different pair is delivered or clear is called.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import task_announcements as api

queue = api.Announcements(capacity=2)
queue.offer('old', 'done', 'Old result')
assert queue.offer('new', 'start', 'Starting')
assert not queue.offer('new', 'start', 'Duplicate')
assert queue.take('new') == 'Starting'
assert not queue.offer('new', 'start', 'Already delivered')
queue.clear()
for step in range(3):
    queue.offer('new', step, str(step))
assert queue.take('new') == '1'
assert queue.take('new') == '2'
assert queue.take('new') is None
print('Passed')
```

## Source

Adapted from [J.E.A.N. · crates/jean-core/src/speech.rs line 86](https://github.com/4Raisan/J.E.A.N./blob/3b34089c83e70cae16f4f1997b3d69f73fbb18b0/crates/jean-core/src/speech.rs#L86) by Rashen Anupama (4Raisan). Inventory T158 · [MIT license](../../LICENSE).
