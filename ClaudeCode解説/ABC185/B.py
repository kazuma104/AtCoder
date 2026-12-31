N, M, T = map(int, input().split())
now = N
last = 0
ok = True
for _ in range(M):
    A, B = map(int, input().split())
    now -= A - last
    if now <= 0:
        ok = False
    now = min(N, now + B - A)
    last = B
now -= T - last
if now <= 0:
    ok = False
print("Yes" if ok else "No")
