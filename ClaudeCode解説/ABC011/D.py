from math import comb


def ways(count, goal):
    # +1 か -1 を count 回選んで、合計が goal になる選び方
    if (count + goal) % 2 != 0 or abs(goal) > count:
        return 0
    return comb(count, (count + goal) // 2)


N, D = map(int, input().split())
X, Y = map(int, input().split())

if X % D != 0 or Y % D != 0:
    print(0.0)
else:
    x, y = X // D, Y // D
    total = 0
    for k in range(N + 1):  # k = 横に動く回数
        a, b = ways(k, x), ways(N - k, y)
        if a and b:
            total += comb(N, k) * a * b
    print(total / 4**N)
