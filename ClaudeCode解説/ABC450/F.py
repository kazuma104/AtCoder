import sys


def main():
    MOD = 998244353
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    ends = [[] for _ in range(N + 1)]
    for i in range(2, 2 + 2 * M, 2):
        ends[data[i + 1]].append(data[i])
    size = 1 << N.bit_length()
    total = [0] * (2 * size)
    times = [1] * (2 * size)

    def double(x):  # 場所 0 〜 x-1 を 2 倍にする
        i = x + size
        while i > 1:
            if i & 1:  # 左の兄弟は、全部が範囲に入る
                total[i - 1] = total[i - 1] * 2 % 998244353
                times[i - 1] = times[i - 1] * 2 % 998244353
            i >>= 1
            total[i] = (total[2 * i] + total[2 * i + 1]) * times[i] % 998244353

    def put(x, value):
        i = x + size
        total[i] = value
        while i > 1:
            i >>= 1
            total[i] = (total[2 * i] + total[2 * i + 1]) * times[i] % 998244353

    put(0, 1)
    for j in range(1, N + 1):
        for x in ends[j]:
            double(x)
        if j < N:
            put(j, -total[1] % MOD)
    print(total[1])


main()
