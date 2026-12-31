import numpy as np

N = int(input())
candles = [tuple(map(int, input().split())) for _ in range(N)]
candles.append((0, 0))  # 出発点
candles.sort()
start = candles.index((0, 0))
N += 1
X = np.array([x for x, a in candles], dtype=np.int64)
A = np.array([a for x, a in candles], dtype=np.int64)
k = np.arange(N + 1, dtype=np.int64)
MINUS = -10**17

# left[l][k] = 長さ length の区間 [l, l+length-1] の左端にいるとき
left = np.full((N, N + 1), MINUS, dtype=np.int64)
left[start] = 0  # これから消す本数は、自由に決めてよい
right = left.copy()
ans = 0


def arrive(before, distance, a):
    # before から distance 動いて、長さ a のろうそくに着く
    value = before - distance[:, None] * k
    result = value.copy()
    # 消すと k が 1 減る
    result[:, :-1] = np.maximum(result[:, :-1], value[:, 1:] + a[:, None])
    return np.maximum(result, MINUS)


for length in range(2, N + 1):
    n = N - length + 1  # 区間の数
    l = np.arange(n)
    r = l + length - 1
    # 左端 l へ動く（前の区間は [l+1, r]）
    new_left = np.maximum(
        arrive(left[1:n + 1], X[l + 1] - X[l], A[l]),
        arrive(right[1:n + 1], X[r] - X[l], A[l]))
    # 右端 r へ動く（前の区間は [l, r-1]）
    new_right = np.maximum(
        arrive(right[:n], X[r] - X[r - 1], A[r]),
        arrive(left[:n], X[r] - X[l], A[r]))
    left, right = new_left, new_right
    ans = max(ans, int(left[:, 0].max()), int(right[:, 0].max()))
print(ans)
