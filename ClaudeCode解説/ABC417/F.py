import sys


def main():
    MOD = 998244353
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    value = data[2:2 + N]  # value[l] = l から始まる区間の値
    start = bytearray([1]) * N + bytearray([1])  # 最後に番兵
    value.append(0)
    inverse = [0, 1] + [0] * N
    for i in range(2, N + 1):
        inverse[i] = (MOD - MOD // i) * inverse[MOD % i] % MOD
    for i in range(2 + N, 2 + N + 2 * M, 2):
        l, r = data[i] - 1, data[i + 1]
        for x in (l, r):  # x で区間を切る
            if not start[x]:
                value[x] = value[start.rfind(1, 0, x)]
                start[x] = 1
        total = 0
        a = l
        while a < r:
            b = start.find(1, a + 1)
            total += value[a] * (b - a)
            start[a] = 0
            a = b
        start[l] = 1
        value[l] = total % MOD * inverse[r - l] % MOD
    ans = []
    for i in range(N):
        if start[i]:
            v = value[i]
        ans.append(v)
    print(*ans)


main()
