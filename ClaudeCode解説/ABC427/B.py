N = int(input())
A = [1]
for _ in range(N):
    A.append(sum(sum(map(int, str(x))) for x in A))
print(A[N])
