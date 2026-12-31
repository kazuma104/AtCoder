def main():
    N, K = map(int, input().split())
    P = list(map(int, input().split()))
    MOD = 998244353

    def sliding(width):  # 長さ width の窓の転倒数の、全部の窓についての合計
        bit = [0] * (N + 1)
        inversions = 0
        total = 0
        for r in range(N):
            x = P[r]
            size = min(r, width)  # 今、窓に入っている個数
            if r >= width:  # 左を除く
                y = P[r - width]
                i = y
                while i <= N:
                    bit[i] -= 1
                    i += i & -i
                s = 0
                i = y
                while i:
                    s += bit[i]
                    i &= i - 1
                inversions -= s
                size -= 1
            s = 0
            i = x
            while i:
                s += bit[i]
                i &= i - 1
            inversions += size - s
            i = x
            while i <= N:
                bit[i] += 1
                i += i & -i
            if r >= width - 1:
                total += inversions
        return total

    average = sliding(K) % MOD * pow(N - K + 1, -1, MOD)
    print((sliding(N) - average + K * (K - 1) * pow(4, -1, MOD)) % MOD)


main()
