def S(n):
    return sum(map(int, str(n)))


def next_number(n):
    # n 以上で、x / S(x) が最小の x を求める
    best = n
    for d in range(1, 17):
        p = 10**d
        x = n // p * p + (p - 1)  # 下 d 桁を 9 にする
        # x / S(x) < best / S(best) を掛け算で比べる
        if x * S(best) < best * S(x):
            best = x
    return best


K = int(input())
n = 0
for _ in range(K):
    n = next_number(n + 1)
    print(n)
