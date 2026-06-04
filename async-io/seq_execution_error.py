import asyncio

class Rock:
    def __await__(self):
        value_sent_in = yield 7
        print("Value sent in:", value_sent_in)
        next_value = yield value_sent_in
        print("Next value ", next_value)
        return next_value
    
async def main():
    rock = Rock()
    value_sent_out = await rock
    print("Value sent out:", value_sent_out)
    return 23

asyncio.run(main())

# Output
# (demo-fastapi) ➜  demo-fastapi git:(dev) ✗ uv run async-io/seq_execution_error.py
# Traceback (most recent call last):
#   File "/home/aubergine/Desktop/Projects/fastAPI learning/demo-fastapi/async-io/seq_execution_error.py", line 17, in <module>
#     asyncio.run(main())
#     ~~~~~~~~~~~^^^^^^^^
#   File "/home/aubergine/.local/share/uv/python/cpython-3.13.7-linux-x86_64-gnu/lib/python3.13/asyncio/runners.py", line 195, in run
#     return runner.run(main)
#            ~~~~~~~~~~^^^^^^
#   File "/home/aubergine/.local/share/uv/python/cpython-3.13.7-linux-x86_64-gnu/lib/python3.13/asyncio/runners.py", line 118, in run
#     return self._loop.run_until_complete(task)
#            ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^
#   File "/home/aubergine/.local/share/uv/python/cpython-3.13.7-linux-x86_64-gnu/lib/python3.13/asyncio/base_events.py", line 725, in run_until_complete
#     return future.result()
#            ~~~~~~~~~~~~~^^
#   File "/home/aubergine/Desktop/Projects/fastAPI learning/demo-fastapi/async-io/seq_execution_error.py", line 13, in main
#     value_sent_out = await rock
#                      ^^^^^^^^^^
#   File "/home/aubergine/Desktop/Projects/fastAPI learning/demo-fastapi/async-io/seq_execution_error.py", line 5, in __await__
#     value_sent_in = yield 7
#                     ^^^^^^^
# RuntimeError: Task got bad yield: 7

# REASON

# On await, a generator/iterator is expected to be returned. 
# But it return 7, which is not iterable
# On the other hand, if we use main.send(value)
# It would not give this error because in that case, 
# the control is not given to the event loop, but we manage the return values ourselves

