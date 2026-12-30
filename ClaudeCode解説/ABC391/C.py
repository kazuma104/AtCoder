import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
nest = list(range(N + 1))
count = [1] * (N + 1)
many = 0
for _ in range(Q):
    q = input().split()
    if q[0] == "2":
        print(many)
    else:
        p, h = int(q[1]), int(q[2])
        old = nest[p]
        if count[old] == 2:
            many -= 1
        count[old] -= 1
        if count[h] == 1:
            many += 1
        count[h] += 1
        nest[p] = h
