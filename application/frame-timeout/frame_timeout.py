import asyncio


async def first_frame(pool, usable, seconds=2):
    async def read():
        async with pool as frames:
            async for frame in frames:
                if usable(frame):
                    return frame
                await asyncio.sleep(0)
        raise EOFError("Capture ended without a usable frame")

    if seconds <= 0:
        raise ValueError("Expected a positive timeout")
    return await asyncio.wait_for(read(), seconds)
