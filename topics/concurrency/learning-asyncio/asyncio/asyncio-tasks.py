import asyncio


async def count(number: int, delay: float) -> int | None:
    await asyncio.sleep(delay)
    return number if number > 50 else None


async def main():
    inputs = [(50, 0.1), (51, 0.05), (52, 0)]

    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(count(number, delay)) for number, delay in inputs]
        for index, task in enumerate(tasks, start=1):
            result = await task
            if result is not None:
                print(f"First match in input order: {result} at position {index}")
                break
        else:
            print("No match")
    # Even after the break, the group waits for every task it started.

    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(count(number, delay)) for number, delay in inputs]
        async for task in asyncio.as_completed(tasks):
            print("Completion order:", task.result())


if __name__ == "__main__":
    asyncio.run(main())
