N, Q = map(int, input().split())
p = [0] * (N + 1)
for _ in range(Q):
    c, x = map(int, input().split())
    if c == 3:
        print("Yes" if p[x] >= 2 else "No")
    else:
        p[x] += c
