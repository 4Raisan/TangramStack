<h1><img src="assets/banner.svg" width="100%" alt="Merged Media Verifier"></h1>

Inspect the result with ffprobe and check its actual streams against the selection.

![Local file → Streams → Selection → Result](assets/architecture.svg)

## Use in your project

Copy [media_verifier.py](media_verifier.py) into your project. Install FFmpeg and pass a trusted ffprobe executable. Supply expected fields using ffprobe names such as codec_name, height or channels. This checks stream metadata, not full playback. The example injects probe output.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import media_verifier as api

from types import SimpleNamespace

def run(args, **options):
    return SimpleNamespace(stdout='{"streams":[{"codec_type":"video","height":720}]}')

assert api.verify('clip.mp4', {'video': {'height': 720}}, run=run)
try:
    api.verify('clip.mp4', {'audio': {}}, run=run)
except ValueError:
    pass
else:
    raise AssertionError('Missing audio was accepted')
print('Passed')
```

## Source

Adapted from [YT-Duo · src/ytduo/engine.py line 525](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/src/ytduo/engine.py#L525) by Rashen Anupama (4Raisan). Inventory T086 · [MIT license](../../LICENSE).
