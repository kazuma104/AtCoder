from bisect import bisect_right

N, T = map(int, input().split())
S = input()
X = list(map(int, input().split()))
left = sorted(x for x, s in zip(X, S) if s == "0")
ans = 0
for x, s in zip(X, S):
    if s == "1":
        ans += bisect_right(left, x + 2 * T) - bisect_right(left, x)
print(ans)
