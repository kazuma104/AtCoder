N, M = map(int, input().split())
A = sorted(map(int, input().split()))
B = sorted(map(int, input().split()))
total = 0
k = 0  # 箱を渡した人数
for a in A:
    if k < M and a >= B[k]:
        total += a
        k += 1
print(total if k == M else -1)
