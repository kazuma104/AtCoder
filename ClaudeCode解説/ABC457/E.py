import sys
from bisect import bisect_left, bisect_right


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    L, R = data[2:2 + 2 * M:2], data[3:3 + 2 * M:2]
    q = 2 + 2 * M
    Q = data[q]
    S, T = data[q + 1::2], data[q + 2::2]
    from_left = [[] for _ in range(N + 1)]  # 左はしごとの、右はし
    from_right = [[] for _ in range(N + 1)]  # 右はしごとの、左はし
    for l, r in zip(L, R):
        from_right[r].append(l)
    for r in range(1, N + 1):  # r の小さい順なので、from_left は小さい順に並ぶ
        for l in from_right[r]:
            from_left[l].append(r)
        from_right[r].sort()
    ask = [[] for _ in range(N + 1)]
    for i in range(Q):
        ask[T[i]].append(i)
    ans = ["No"] * Q
    bit = [0] * (N + 1)
    total = 0
    for t in range(1, N + 1):
        for l in from_right[t]:
            total += 1
            while l <= N:
                bit[l] += 1
                l += l & -l
        for i in ask[t]:
            s = S[i]
            a, b = from_left[s], from_right[t]
            x = bisect_right(a, t) - 1
            y = bisect_left(b, s)
            if x < 0 or y == len(b):
                continue
            if a[x] == t:  # ちょうど同じ布がある
                n = total
                k = s - 1
                while k:
                    n -= bit[k]
                    k &= k - 1
                if n >= 2:
                    ans[i] = "Yes"
            elif b[y] <= a[x] + 1:
                ans[i] = "Yes"
    print("\n".join(ans))


main()
