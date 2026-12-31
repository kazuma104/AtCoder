import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    NONE = -(1 << 60)
    bit = [NONE] * (N + 2)  # 場所 s + 1 に dp[s] - plus を置く
    i = 1
    while i <= N + 1:
        bit[i] = 0
        i += i & -i
    plus = 0
    M = 0
    best = 0  # dp の最大 - plus
    for p in data[1:]:
        if p > M:
            x = best  # 全体に 1 を足した後の、dp[M] - plus
            plus += 1
            i = M + 1
            M = p
        else:
            x = NONE
            i = p
            while i:
                if bit[i] > x:
                    x = bit[i]
                i &= i - 1
            x += 1
            if x > best:
                best = x
            i = p + 1
        while i <= N + 1:
            if bit[i] < x:
                bit[i] = x
            i += i & -i
    print(best + plus)


main()
