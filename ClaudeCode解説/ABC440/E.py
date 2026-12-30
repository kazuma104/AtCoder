from heapq import heappush, heappop

N, K, X = map(int, input().split())
A = sorted(map(int, input().split()), reverse=True)
top = A[0] * K
d = [A[0] - a for a in A]
print(top)
# (d の合計, 最後の番号, 選んだ個数)
heap = [(d[1], 1, 1)] if N > 1 else []
for _ in range(X - 1):
    s, j, k = heappop(heap)
    print(top - s)
    if k < K:
        heappush(heap, (s + d[j], j, k + 1))
    if j + 1 < N:
        heappush(heap, (s - d[j] + d[j + 1], j + 1, k))
