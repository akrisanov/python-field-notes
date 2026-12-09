import asyncio


async def f():
    await asyncio.sleep(0)
    print("Done!")


if __name__ == "__main__":
    # Show the low-level equivalent of asyncio.run(f()) for this coroutine.
    loop = asyncio.new_event_loop()
    try:
        loop.run_until_complete(f())
    finally:
        loop.close()
