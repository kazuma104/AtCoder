N, K = map(int, input().split())
A = list(map(int, input().split()))
B = sorted(A)
different = [i for i in range(N) if A[i] != B[i]]
if not different or different[-1] - different[0] + 1 <= K:
    print("Yes")
else:
    print("No")
