N, T = map(int, input().split())
A = list(map(int, input().split()))

lowest = A[0]  # ここまでの最小の値段
gains = []
for a in A:
    lowest = min(lowest, a)
    gains.append(a - lowest)
print(gains.count(max(gains)))
