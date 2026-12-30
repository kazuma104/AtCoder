def main():
    MOD = 998244353
    N = int(input())
    A = list(map(int, input().split()))
    f = [0] * N
    memo = {}  # (歩幅, 余り) -> (場所, その場所から先の合計)
    for i in range(N - 1, -1, -1):
        a = A[i]
        if i + a >= N:  # どこにも進めない
            f[i] = 1
            continue
        key = a * N + i % a
        end, total = memo.get(key, (N, 0))
        for j in range(i + a, end, a):  # まだ足していない場所だけ
            total += f[j]
        total %= MOD
        memo[key] = (i + a, total)
        f[i] = (1 + total) % MOD
    print(f[0])


main()
