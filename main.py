import asyncio
import random

sem = asyncio.Semaphore(5)

async def task(n):
    async with sem:
        print(f'Task {n} started')
        await asyncio.sleep(random.randint(1, 3))
        print(f'Task {n} finished')

async def main():
    tasks = [task(i) for i in range(10)]
    await asyncio.gather(*tasks)

async def task2(n):
    async with sem:
        print(f'Task2 {n} started')
        await asyncio.sleep(random.randint(1, 3))
        print(f'Task2 {n} finished')

async def main2():
    tasks = [task2(i) for i in range(10)]
    await asyncio.gather(*tasks)

async def task3(n):
    async with sem:
        print(f'Task3 {n} started')
        await asyncio.sleep(random.randint(1, 3))
        print(f'Task3 {n} finished')

async def main3():
    tasks = [task3(i) for i in range(10)]
    await asyncio.gather(*tasks)

async def all_tasks():
    await main()
    await main2()
    await main3()

asyncio.run(all_tasks())

async def task4(n):
    async with sem:
        print(f'Task4 {n} started')
        await asyncio.sleep(random.randint(1, 3))
        print(f'Task4 {n} finished')

async def main4():
    tasks = [task4(i) for i in range(10)]
    await asyncio.gather(*tasks)

async def all_tasks2():
    await main4()

asyncio.run(all_tasks2())

async def task5(n):
    async with sem:
        print(f'Task5 {n} started')
        await asyncio.sleep(random.randint(1, 3))
        print(f'Task5 {n} finished')

async def main5():
    tasks = [task5(i) for i in range(10)]
    await asyncio.gather(*tasks)

async def all_tasks3():
    await main5()

asyncio.run(all_tasks3())