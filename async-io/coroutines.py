# await in coroutines and task

import asyncio

async def cor_1():
    print("Hello")

async def cor_2():
    await asyncio.sleep(1)
    print("Hello from cor_2")

async def main():
    task = asyncio.create_task(cor_1())
    for _ in range(3):
        await cor_2()
    print("Outside for")
    await task
    print("End main")

asyncio.run(main()) 

# Event loop
# create_task -> adds that task to event loop
# await cor_2() - directly calling the coroutine - so synchronous
# cor_2 sleep - gets added to event loop, 
# Meanwhile the task added to event loop gets executed
# and after that the cor_2 is executed continuously for 3 times


# Output
# (demo-fastapi) ➜  demo-fastapi git:(dev) ✗ uv run async-io/coroutines.py
# Hello
# Hello from cor_2
# Hello from cor_2
# Hello from cor_2
# Outside for
# End main
