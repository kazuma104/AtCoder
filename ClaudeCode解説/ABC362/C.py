import sys
input = sys.stdin.readline

N = int(input())
ranges = [tuple(map(int, input().split())) for _ in range(N)]
if sum(l for l, r in ranges) <= 0 <= sum(r for l, r in ranges):
    need = -sum(l for l, r in ranges)
    X = []
    for l, r in ranges:
        add = min(need, r - l)
        X.append(l + add)
        need -= add
    print("Yes")
    print(*X)
else:
    print("No")
