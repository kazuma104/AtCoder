from itertools import accumulate

N, K = map(int, input().split())
a = list(map(int, input().split()))

P = [0] + list(accumulate(a))  # P[i] = 最初の i 個の合計
print(sum(P[i + K] - P[i] for i in range(N - K + 1)))
