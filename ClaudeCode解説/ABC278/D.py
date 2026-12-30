import sys
input = sys.stdin.readline

N = int(input())
A = list(map(int, input().split()))
base = 0
add = {i: a for i, a in enumerate(A, 1)}
for _ in range(int(input())):
    query = list(map(int, input().split()))
    if query[0] == 1:
        base = query[1]
        add = {}
    elif query[0] == 2:
        _, i, x = query
        add[i] = add.get(i, 0) + x
    else:
        print(base + add.get(query[1], 0))
