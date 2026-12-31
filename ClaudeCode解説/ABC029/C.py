from itertools import product

N = int(input())
for letters in product("abc", repeat=N):
    print("".join(letters))
