import asyncio
import random
import time

import janus


async def main():
    queue: janus.Queue[int | None] = janus.Queue()
    try:
        async with asyncio.TaskGroup() as group:
            group.create_task(asyncio.to_thread(data_source, queue))
            while True:
                data = await queue.async_q.get()
                try:
                    if data is None:
                        break
                    print(f"Got {data} off queue")
                finally:
                    queue.async_q.task_done()
    finally:
        await queue.aclose()

    print("Done.")


def data_source(queue: janus.Queue[int | None]) -> None:
    """The blocking code running in a thread.

    Short executor jobs can return their result directly. Janus can buffer
    multiple values when a producer thread needs to communicate with a coroutine.
    """
    for _ in range(10):
        r = random.randint(0, 4)
        time.sleep(r)
        queue.sync_q.put(r)  # place data into the Janus queue
    queue.sync_q.put(None)  # tell the async consumer to stop


if __name__ == "__main__":
    asyncio.run(main())
