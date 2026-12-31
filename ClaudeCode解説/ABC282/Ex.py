from bisect import bisect_left, bisect_right
from itertools import accumulate


def main():
    N, S = map(int, input().split())
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))
    total = [0] + list(accumulate(B))
    # 左は「自分以下」、右は「自分より小さい」手前まで
    left = [-1] * N
    right = [N] * N
    stack = []
    for i in range(N):
        while stack and A[stack[-1]] > A[i]:
            right[stack.pop()] = i
        if stack:
            left[i] = stack[-1]
        stack.append(i)

    ans = 0
    for m in range(N):
        L, R = left[m], right[m]
        rest = S - A[m]
        if rest < 0:
            continue
        if m - L <= R - m:  # l を全部試す
            for l in range(L + 1, m + 1):
                # total[r + 1] <= rest + total[l]
                ans += bisect_right(total, rest + total[l], m + 1, R + 1) - (m + 1)
        else:  # r を全部試す
            for r in range(m, R):
                # total[l] >= total[r + 1] - rest
                ans += m + 1 - bisect_left(total, total[r + 1] - rest, L + 1, m + 1)
    print(ans)


main()
