n, m = map(int, input().split())
x = list(map(int, input().split()))
y = list(map(int, input().split()))


def total_length(a):
    # すべての組の差の合計
    k = len(a)
    return sum(v * (2 * i - k + 1) for i, v in enumerate(a))


print(total_length(x) * total_length(y) % (10**9 + 7))
