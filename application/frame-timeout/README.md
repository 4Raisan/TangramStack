<h1><img src="assets/banner.svg" width="100%" alt="Frame Read Timeout"></h1>

Open a free-threaded capture pool, wait for a usable frame and abandon a stalled read.

![Capture pool → Read frame → Deadline → Cleanup](assets/architecture.svg)

## Use in your project

Copy [frame_timeout.py](frame_timeout.py) into your project. Provide an async context manager that releases its pool on exit. Its async iterator should yield detached frame data and support cancellation. The timeout includes startup and allows cleanup to finish.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import frame_timeout as api

import asyncio
from contextlib import asynccontextmanager

closed = []

@asynccontextmanager
async def pool(stall):
    async def frames():
        yield b''
        if stall:
            await asyncio.Event().wait()
        yield b'pixels'
    try:
        yield frames()
    finally:
        closed.append(True)

async def check():
    assert await api.first_frame(pool(False), bool) == b'pixels'
    try:
        await api.first_frame(pool(True), bool, 0.03)
    except asyncio.TimeoutError:
        pass
    assert len(closed) == 2

asyncio.run(check())
print('Passed')
```

## Source

Adapted from [Hannah · src/WindowCapture.cs line 141](https://github.com/4Raisan/Hannah/blob/edbaa2c940b13f3eca2863ae5a16450b10a2c7f7/src/WindowCapture.cs#L141) by Rashen Anupama (4Raisan). Inventory T059 · [MIT license](../../LICENSE).
