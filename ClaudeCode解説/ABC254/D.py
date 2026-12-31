from collections import Counter

N = int(input())
square = [1] * (N + 1)  # 割り切れる一番大きい平方数
k = 2
while k * k <= N:
    for m in range(k * k, N + 1, k * k):
        square[m] = k * k
    k += 1
count = Counter(i // square[i] for i in range(1, N + 1))
print(sum(c * c for c in count.values()))
