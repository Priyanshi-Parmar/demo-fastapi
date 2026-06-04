import asyncio

class Rock:
    def __await__(self):
        value_sent_in = yield 7
        print("Value sent in:", value_sent_in)
        next_value = yield value_sent_in
        print("Next value ", next_value)
        return next_value
    
async def func_1():
    rock = Rock()
    value_sent_out = await rock
    print("Value sent out:", value_sent_out)
    return 23

async def main():
    print("In main")
    value = await func_1()
    print("Value main ", value)
    return 90

coroutine = main()
print(coroutine)
value_1 = coroutine.send(None)
print("Value_1 ", value_1)
value_2 = coroutine.send(42)
print("Value 2", value_2)
try:
    coroutine.send(67)
except StopIteration as e:
    print("Value 3", e.value)



# Output\

# If try catch is removed
# (demo-fastapi) ➜  demo-fastapi git:(dev) ✗ uv run async-io/seq_execution_multiple_layers.py
# <coroutine object main at 0x7ad729beab50>
# In main
# Value_1  7
# Value sent in: 42
# Value 2 42
# Next value  67
# Value sent out: 67
# Value main  23
# Traceback (most recent call last):
#   File "/home/aubergine/Desktop/Projects/fastAPI learning/demo-fastapi/async-io/seq_execution_multiple_layers.py", line 29, in <module>
#     value_3 = coroutine.send(67)
# StopIteration: 90

# With try catch
# (demo-fastapi) ➜  demo-fastapi git:(dev) ✗ uv run async-io/seq_execution_multiple_layers.py
# <coroutine object main at 0x74638d14ab50>
# In main
# Value_1  7
# Value sent in: 42
# Value 2 42
# Next value  67
# Value sent out: 67
# Value main  23
# Value 3 90