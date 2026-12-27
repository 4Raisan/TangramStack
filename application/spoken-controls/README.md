<h1><img src="assets/banner.svg" width="100%" alt="Spoken Task Controls"></h1>

Accept a small set of exact spoken commands only while a task is active.

![Transcript → Task → Phrase → Intent](assets/architecture.svg)

## Use in your project

Copy [spoken_controls.py](spoken_controls.py) into your project. Feed final transcripts only. Supply your own phrase map for other languages. This returns an intent. Your task manager decides whether the speaker may carry it out.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import spoken_controls as api

assert api.control(' TASK  status?', True) == 'status'
assert api.control('stop task', False) is None
assert api.control('do not cancel task', True) is None
assert api.control('stop task', True) == 'cancel'
print('Passed')
```

## Source

Adapted from [J.E.A.N. · crates/jean-core/src/speech.rs line 29](https://github.com/4Raisan/J.E.A.N./blob/3b34089c83e70cae16f4f1997b3d69f73fbb18b0/crates/jean-core/src/speech.rs#L29) by Rashen Anupama (4Raisan). Inventory T157 · [MIT license](../../LICENSE).
