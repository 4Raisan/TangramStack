<h1><img src="assets/banner.svg" width="100%" alt="Audio Stream Quality Selector"></h1>

Select an audio-only stream that meets the requested delivery policy.

![Formats → Audio only → Policy → Selection](assets/architecture.svg)

## Use in your project

Copy [audio_selector.py](audio_selector.py) into your project. Supply normalized audio and video codec names and numeric abr values in kilobits per second. Nonempty codec preferences restrict selection and break bitrate ties. Compare streams of the same language and channel layout.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import audio_selector as api

a = dict(acodec='opus', vcodec='none', abr=128)
b = dict(a, acodec='aac', abr=192)
items = [a, b, dict(a, vcodec='av1', abr=320)]
assert api.select_audio(items) == b
assert api.select_audio(items, maximum=160) == a
assert api.select_audio(items, ['flac']) is None
print('Passed')
```

## Source

Adapted from [YT-Duo · src/ytduo/selector.py line 236](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/src/ytduo/selector.py#L236) by Rashen Anupama (4Raisan). Inventory T258 · [MIT license](../../LICENSE).
