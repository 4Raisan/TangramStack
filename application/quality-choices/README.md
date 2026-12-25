<h1><img src="assets/banner.svg" width="100%" alt="Quality Choice Builder"></h1>

Derive available video heights from format metadata for a quality selector.

![Format list → Policy → Preference → Menu](assets/architecture.svg)

## Use in your project

Copy [quality_choices.py](quality_choices.py) into your project. Pass format dictionaries with height, vcodec and acodec. The optional predicate can limit choices by container or decoder support. Heights alone cannot guarantee a compatible audio stream.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import quality_choices as api

streams = [dict(vcodec='av1', acodec='none', height=h) for h in (720, 720, 1080)]
streams.append(dict(vcodec='h264', acodec='aac', height=480))
assert api.heights(streams) == [1080, 720]
assert api.heights(streams, lambda s: s['vcodec'] == 'h264') == [480]
print('Passed')
```

## Source

Adapted from [YT-Duo · src/ytduo/selector.py line 272](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/src/ytduo/selector.py#L272) by Rashen Anupama (4Raisan). Inventory T090 · [MIT license](../../LICENSE).
