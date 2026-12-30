from itertools import product

N = int(input())
count = 0
for length in range(3, len(str(N)) + 1):
    for digits in product("357", repeat=length):
        if len(set(digits)) == 3 and int("".join(digits)) <= N:
            count += 1
print(count)
