import sys
input = sys.stdin.readline

N = int(input())
A, B = [], []
for _ in range(N):
    a, b = map(int, input().split())
    A.append(a)
    B.append(b)
A.sort()
B.sort()
m = N // 2
if N % 2 == 1:
    print(B[m] - A[m] + 1)
else:
    print((B[m - 1] + B[m]) - (A[m - 1] + A[m]) + 1)
