X = int(input())
N = int(input())
W = list(map(int, input().split()))
on = [False] * N
for _ in range(int(input())):
    p = int(input()) - 1
    X += -W[p] if on[p] else W[p]
    on[p] = not on[p]
    print(X)
