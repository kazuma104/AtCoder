import sys


def main():
    data = list(map(int, sys.stdin.read().split()))
    N, K = data[0], data[1]
    P = data[2:]
    OFFSET = N + 5
    c1 = [0] * (4 * N + 20)  # 最大は左、最小は右
    c2 = [0] * (4 * N + 20)  # 最大は右、最小は左
    c3 = [0] * (4 * N + 20)  # 両方とも右
    big = [0] * N  # 右側の、真ん中からの最大
    small = [0] * N
    ans = N  # 長さ 1 の区間
    stack = [(0, N)]
    while stack:
        l, r = stack.pop()
        if r - l < 2:
            continue
        m = (l + r) // 2
        stack.append((l, m))
        stack.append((m, r))
        a = b = P[m]
        for j in range(m, r):
            x = P[j]
            if x > a:
                a = x
            if x < b:
                b = x
            big[j] = a
            small[j] = b
            c3[a - b - j + OFFSET] += 1

        p = q = m  # 最大が左にあるのは j < p、最小が左にあるのは j < q
        a = b = P[m - 1]
        for i in range(m - 1, l - 1, -1):
            x = P[i]
            if x > a:
                a = x
            if x < b:
                b = x
            while p < r and big[p] < a:
                c1[small[p] + p] += 1
                c2[big[p] - p + OFFSET] -= 1
                if p >= q:  # 初めて「両方とも右」でなくなった
                    c3[big[p] - small[p] - p + OFFSET] -= 1
                p += 1
            while q < r and small[q] > b:
                c1[small[q] + q] -= 1
                c2[big[q] - q + OFFSET] += 1
                if q >= p:
                    c3[big[q] - small[q] - q + OFFSET] -= 1
                q += 1
            # 1. 両方とも左
            low = a - b + i - K
            if low < m:
                low = m
            high = p if p < q else q
            if high > low:
                ans += high - low
            # 2. と 3.
            if q < p:
                for k in range(K + 1):
                    if a + i - k >= 0:
                        ans += c1[a + i - k]
            elif p < q:
                for k in range(K + 1):
                    ans += c2[b - i + k + OFFSET]
            # 4. 両方とも右
            for k in range(K + 1):
                ans += c3[k - i + OFFSET]

        for j in range(m, r):  # 表を元にもどす
            c1[small[j] + j] = 0
            c2[big[j] - j + OFFSET] = 0
            c3[big[j] - small[j] - j + OFFSET] = 0
    print(ans)


main()
