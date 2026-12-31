import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    MOD = 998244353
    change = [0] * (N + 3)
    end = [[] for _ in range(N + 1)]  # end[r] = 右はしが r の色の、左はし
    for i in range(2, 2 + 2 * M, 2):
        l, r = data[i], data[i + 1]
        if l < r:
            change[l + 1] += 1
            change[r + 1] -= 1
            end[r].append(l)
    # 添え字を 2 ずらして、-2, -1 番目も 0 として使えるようにする
    f = [0] * (N + 3)
    H = [0] * (N + 3)
    S = [0] * (N + 3)
    f[2] = H[2] = 1

    def g(l, j):  # 左はし l の色の、g[j]
        if j < l + 1:
            return 0
        t = (j - l - 1) // 2 + 1  # 足す個数
        first = H[j - 2 * t]
        return H[j] - first if t % 2 == 0 else H[j] + first  # 2 ずらしているので H[j]

    count = 0
    for i in range(1, N + 1):
        count += change[i]
        s = 0
        if i >= 2:
            s = count * f[i] - S[i]  # f[i - 2] と S[i - 2]
            for r in (i - 2, i - 1):
                if r >= 0:
                    for l in end[r]:
                        s += g(l, i - 2)
            s %= MOD
        S[i + 2] = s
        f[i + 2] = (f[i + 1] + s) % MOD
        H[i + 2] = (f[i + 2] - H[i]) % MOD
    print(f[N + 2])


main()
