N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
C = list(map(int, input().split()))
LOW = -(10**18)
a, b, c = 0, LOW, LOW
for i in range(N):
    c = max(b, c) + C[i]
    b = max(a, b) + B[i] if i > 0 else LOW  # 最初のブロックは必ず頭
    a += A[i]
print(c)
