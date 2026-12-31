N, Q = map(int, input().split())
pos = {"L": 0, "R": 1}
ans = 0
for _ in range(Q):
    h, t = input().split()
    t = int(t) - 1
    a = pos[h]
    b = pos["R" if h == "L" else "L"]
    d = (t - a) % N
    e = (b - a) % N
    if e < d:
        d = N - d
    ans += d
    pos[h] = t
print(ans)
