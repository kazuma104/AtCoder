from itertools import product

A, B, C, D = map(int, input())

for ops in product("+-", repeat=3):
    total = A
    for op, x in zip(ops, (B, C, D)):
        if op == "+":
            total += x
        else:
            total -= x
    if total == 7:
        print(f"{A}{ops[0]}{B}{ops[1]}{C}{ops[2]}{D}=7")
        break
