from bisect import bisect_left

N, K = map(int, input().split())
P = list(map(int, input().split()))
tops = []  # 山の一番上の数（小さい順）
below = [0] * (N + 1)
height = [0] * (N + 1)
ans = [-1] * (N + 1)
for turn, x in enumerate(P, 1):
    i = bisect_left(tops, x)
    if i < len(tops):
        below[x] = tops[i]
        height[x] = height[tops[i]] + 1
        tops[i] = x
    else:
        height[x] = 1
        tops.append(x)
    if height[x] == K:
        del tops[i]
        while x > 0:  # 下へたどる
            ans[x] = turn
            x = below[x]
print("\n".join(map(str, ans[1:])))
