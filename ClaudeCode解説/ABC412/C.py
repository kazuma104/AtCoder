from bisect import bisect_right

for _ in range(int(input())):
    N = int(input())
    S = list(map(int, input().split()))
    x, goal = S[0], S[-1]
    middle = sorted(S[1:-1])
    ans = 2
    while goal > 2 * x:
        k = bisect_right(middle, 2 * x) - 1
        if k < 0 or middle[k] <= x:
            ans = -1
            break
        x = middle[k]
        ans += 1
    print(ans)
