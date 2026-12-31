import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    values = [[] for _ in range(M + 1)]  # 時刻ごとの、役に立つ数
    for i in range(1, N + 1):
        a = data[1 + i]
        t = 1 if a >= 0 else max(1, (-a + i - 1) // i)  # 0 以上になる最初の時刻
        x = a + i * t
        while x < N and t <= M:
            values[t].append(x)
            x += i
            t += 1
    out = []
    for t in range(1, M + 1):
        exist = set(values[t])
        m = 0
        while m in exist:
            m += 1
        out.append(m)
    print("\n".join(map(str, out)))


main()
