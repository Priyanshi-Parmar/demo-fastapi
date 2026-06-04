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

# Output
# (demo-fastapi) ➜  demo-fastapi git:(dev) ✗ uv run async-io/seq_execution_2.py 
# <coroutine object main at 0x74b037beab50>
# Intermediate value  7
# Value sent in: 42
# next value  42
