import asyncio
import time

async def async_task():
    print("Async task started")
    await asyncio.sleep(2)  # non-blocking sleep
    print("Async task finished")

async def async_task2():
    print("Async task 2 started")
    await asyncio.sleep(1)  # non-blocking sleep
    print("Async task 2finished")

def normal_task(name, delay):
    print(f"{name} started")
    time.sleep(delay)  # BLOCKING sleep (but here delay=0)
    print(f"{name} finished")

async def main():
    # Start async tasks concurrently
    results = await asyncio.gather(
        async_task(),
        async_task2()
    )

    # Run normal tasks afterwards
    normal_task("Task 2", 0)
    normal_task("Task 3", 0)


asyncio.run(main())