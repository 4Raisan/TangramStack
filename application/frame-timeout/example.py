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
