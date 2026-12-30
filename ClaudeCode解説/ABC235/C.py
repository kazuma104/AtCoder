import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
A = list(map(int, input().split()))
places = {}
for i, a in enumerate(A, 1):
    places.setdefault(a, []).append(i)
for _ in range(Q):
    x, k = map(int, input().split())
    p = places.get(x, [])
    print(p[k - 1] if len(p) >= k else -1)
