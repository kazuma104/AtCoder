X, N = map(int, input().split())
p = set(map(int, input().split())) if N > 0 else set()
d = 0
while True:
    if X - d not in p:
        print(X - d)
        break
    if X + d not in p:
        print(X + d)
        break
    d += 1
