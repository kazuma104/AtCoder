N, M = map(int, input().split())
A = list(map(int, input().split()))

last = [-1] * (N + 1)  # 前に出てきた場所
missing = [False] * (N + 1)  # 含まない区間があるか
for i, a in enumerate(A):
    if i - last[a] > M:
        missing[a] = True
    last[a] = i
for v in range(N + 1):
    if missing[v] or N - last[v] > M:
        print(v)
        break
