N, M = map(int, input().split())
A = sorted(map(int, input().split()))
B = sorted(map(int, input().split()))
j = 0
for a in A:
    if j < M and B[j] <= 2 * a:
        j += 1
print(j)
