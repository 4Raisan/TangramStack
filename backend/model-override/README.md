<h1><img src="assets/banner.svg" width="100%" alt="Per-Task Model Override"></h1>

Resolve the effective model for a named task slot and fall back to shared defaults.

![Task → Settings → Fallback → Result](assets/architecture.svg)

## Use in your project

Copy [model_override.py](model_override.py) into your project. Use a mapping keyed by your task names. Missing and blank overrides select the shared default. Check model availability separately.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import model_override as api

settings = {'summary': 'small', 'review': ' '}
assert api.model_for('summary', settings, 'large') == 'small'
assert api.model_for('review', settings, 'large') == 'large'
assert api.model_for('other', settings, 'large') == 'large'
print('Passed')
```

## Source

Adapted from [Cosplay · internal/config/routing.go line 68](https://github.com/4Raisan/Cosplay/blob/52cf7d578a805c4539406e41469fd45444169cdd/internal/config/routing.go#L68) by Rashen Anupama (4Raisan). Inventory T139 · [MIT license](../../LICENSE).
