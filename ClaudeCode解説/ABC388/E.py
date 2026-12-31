N = int(input())
A = list(map(int, input().split()))
i = 0  # 上に乗せる餅
half = N // 2
for b in A[half:]:  # 下に置く餅
    if i < half and 2 * A[i] <= b:
        i += 1
print(i)
