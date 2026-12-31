def main():
    MOD = 998244353
    N = list(map(int, input().strip()))
    # 集まりの状態：3 種類以下はそのまま、4 種類以上は 2 つにまとめる
    BIG = 1 << 10

    def small(s):
        if bin(s).count("1") <= 3:
            return s
        return BIG + (s >> 3 & 1)

    sets = [s for s in range(1, 1 << 10) if bin(s).count("1") <= 3] + [BIG, BIG + 1]
    index = {s: i for i, s in enumerate(sets)}
    step = []  # step[状態 * 3 + 余り] = 数字 0 〜 9 での次の番号
    for s in sets:
        for r in range(3):
            line = []
            for d in range(10):
                if s < BIG:
                    t = small(s | 1 << d)
                else:
                    t = s | (d == 3)
                line.append(index[t] * 3 + (r + d) % 3)
            step.append(line)
    size = len(step)
    loose = [0] * size  # もう小さくなったもの
    tight = -1  # N と同じもの
    for k, x in enumerate(N):
        new = [0] * size
        for i in range(size):
            c = loose[i]
            if c:
                for j in step[i]:
                    new[j] += c
        if k == 0:
            for d in range(1, x):
                new[index[1 << d] * 3 + d % 3] += 1
            tight = index[1 << x] * 3 + x % 3
        else:
            for d in range(x):
                new[step[tight][d]] += 1
            tight = step[tight][x]
            for d in range(1, 10):  # ここから数を始める
                new[index[1 << d] * 3 + d % 3] += 1
        loose = [c % MOD for c in new]
    loose[tight] += 1
    ans = 0
    for i, c in enumerate(loose):
        s = sets[i // 3]
        three = i % 3 == 0
        has = bool(s & 1 << 3) if s < BIG else s == BIG + 1
        kinds = s < BIG and bin(s).count("1") == 3
        if three + has + kinds == 1:
            ans += c
    print(ans % MOD)


main()
