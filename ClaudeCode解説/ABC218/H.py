from heapq import heapify, heappush, heappop

N, R = map(int, input().split())
A = [0] + list(map(int, input().split())) + [0]
R = min(R, N - R)

MINUS = -10**18
B = [MINUS] + [A[i] + A[i + 1] for i in range(N)] + [MINUS]
before = list(range(-1, N + 1))
after = list(range(1, N + 3))
gone = [False] * (N + 2)
heap = [(-B[i], i) for i in range(1, N + 1)]
heapify(heap)

ans = 0
for _ in range(R):
    while True:
        value, i = heappop(heap)
        if not gone[i] and B[i] == -value:
            break
    ans += B[i]
    l, r = before[i], after[i]
    # l, i, r を 1 つにまとめる
    B[i] = B[l] + B[r] - B[i]
    if l > 0:
        gone[l] = True
        before[i] = before[l]
        after[before[l]] = i
    if r <= N:
        gone[r] = True
        after[i] = after[r]
        before[after[r]] = i
    if l == 0 or r == N + 1:
        B[i] = MINUS  # 片方の隣がないので、取り消せない
    heappush(heap, (-B[i], i))
print(ans)
