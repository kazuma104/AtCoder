import numpy as np


def main():
    N, P = map(int, input().split())
    half = N // 2
    D = N * (N - 1) // 2
    z = np.arange(D + 1, dtype=np.int64)
    # power[a] = (1 + z)^a
    power = [np.ones(D + 1, dtype=np.int64)]
    for _ in range(D):
        power.append(power[-1] * (z + 1) % P)
    inv_fact = [1] * (N + 1)
    for i in range(1, N + 1):
        inv_fact[i] = inv_fact[i - 1] * pow(i, -1, P) % P
    # layer[a][b]：前の層が a 個、次の層が b 個
    layer = [[None] * (half + 1) for _ in range(half + 1)]
    for a in range(1, half + 1):
        one = np.ones(D + 1, dtype=np.int64)
        for b in range(1, half + 1):
            one = one * (power[a] - 1) % P
            layer[a][b] = one * power[b * (b - 1) // 2] % P * inv_fact[b] % P
    # dp[(最後の層と同じ偶奇の合計, 違う偶奇の合計)][最後の層の大きさ]、偶奇ごとに分ける
    dp = {(0, 1, 0, 1): np.ones(D + 1, dtype=np.int64)}
    result = np.zeros(D + 1, dtype=np.int64)
    # 頂点の合計が小さい順に処理する
    by_total = [[] for _ in range(N + 1)]
    by_total[1].append((0, 1, 0, 1))
    for total in range(1, N):
        for key in by_total[total]:
            parity, same, other, a = key  # 最後の層の偶奇、同じ偶奇の合計、違う偶奇の合計
            value = dp.pop(key) % P
            for b in range(1, half - other + 1):
                new = (1 - parity, other + b, same, b)
                add = value * layer[a][b] % P
                if new in dp:
                    dp[new] += add
                else:
                    dp[new] = add
                    by_total[total + b].append(new)
    for value in dp.values():  # 残りは、合計が N で、偶数と奇数が半分ずつ
        result = (result + value) % P
    for i in range(1, N):
        result = result * i % P
    # ラグランジュ補間：Σ y_i Π_{j≠i} (z - j) / (i - j)
    whole = [1]  # Π (z - j)
    for j in range(D + 1):
        new = [0] * (len(whole) + 1)
        for k, c in enumerate(whole):
            new[k + 1] = (new[k + 1] + c) % P
            new[k] = (new[k] - j * c) % P
        whole = new
    fact = [1] * (D + 1)
    for i in range(1, D + 1):
        fact[i] = fact[i - 1] * i % P
    weight = []
    for i in range(D + 1):
        d = fact[i] * fact[D - i] % P * (-1) ** (D - i)
        weight.append(int(result[i]) * pow(d, -1, P) % P)
    weight = np.array(weight, dtype=np.int64)
    points = np.arange(D + 1, dtype=np.int64)
    answer = [0] * (D + 1)
    quotient = np.zeros(D + 1, dtype=np.int64)  # whole を (z - i) で割った商の係数
    for k in range(D, -1, -1):
        quotient = (whole[k + 1] + points * quotient) % P
        answer[k] = int((quotient * weight % P).sum()) % P
    print(*answer[N - 1:])


main()
