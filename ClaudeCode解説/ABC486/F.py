import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N, M = data[p], data[p + 1]
        p += 2
        A = sorted(zip(data[p:p + 2 * N:2], data[p + 1:p + 2 * N:2]))
        p += 2 * N
        events = []  # （コスト、重なりの変化）
        stack = []
        for i in range(N):
            a, b = A[i]
            if b > 1:
                stack.append((a, b - 1))
            t = a + 1
            end = A[i + 1][0] if i + 1 < N else 1 << 60
            while stack and t < end:
                a, c = stack.pop()
                m = min(c, end - t)
                events.append((t - a, 1))
                events.append((t - a + m, -1))
                t += m
                if c > m:
                    stack.append((a, c - m))
        events.sort()
        ans = N
        w = 0
        for i in range(len(events) - 1):
            x, change = events[i]
            w += change
            length = events[i + 1][0] - x
            if length == 0 or w == 0:
                continue
            low, high = 0, length + 1  # low 段は全部選べる
            while high - low > 1:
                m = (low + high) // 2
                if w * (m * x + m * (m - 1) // 2) <= M:
                    low = m
                else:
                    high = m
            ans += w * low
            M -= w * (low * x + low * (low - 1) // 2)
            if low < length:
                ans += M // (x + low)  # 最後の段は、買える分だけ
                break
        out.append(ans)
    print("\n".join(map(str, out)))


main()
