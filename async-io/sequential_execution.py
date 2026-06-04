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

coroutine = main()
print(coroutine)  
intermediate_value = coroutine.send(None)
print("Intermediate value ", intermediate_value)
next_value = coroutine.send(42)
print("next value ", next_value)
final_value = coroutine.send(34)
print("Final value ", final_value)

# Output
# (demo-fastapi) ➜  demo-fastapi git:(dev) ✗ uv run async-io/sequential_execution.py
# <coroutine object main at 0x7e967c1eab50>
# Intermediate value  7
# Value sent in: 42
# next value  42
# Next value  34
# Value sent out: 34
# Traceback (most recent call last):
#   File "/home/aubergine/Desktop/Projects/fastAPI learning/demo-fastapi/async-io/sequential_execution.py", line 23, in <module>
#     final_value = coroutine.send(34)
# StopIteration: 23