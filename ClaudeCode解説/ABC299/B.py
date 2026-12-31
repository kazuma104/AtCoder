N, T = map(int, input().split())
C = list(map(int, input().split()))
R = list(map(int, input().split()))
if T not in C:
    T = C[0]
print(max((R[i], i + 1) for i in range(N) if C[i] == T)[1])
