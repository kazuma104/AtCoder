N = int(input())
A = list(map(int, input().split()))
places = [[] for _ in range(N + 1)]
for i, a in enumerate(A, 1):
    places[a].append(i)
ans = sum((N - L + 1) * (L // 2) for L in range(1, N + 1))
for p in places:
    l, r = 0, len(p) - 1
    while l < r:
        if p[l] <= N + 1 - p[r]:
            ans -= p[l] * (r - l)
            l += 1
        else:
            ans -= (N + 1 - p[r]) * (r - l)
            r -= 1
print(ans)
