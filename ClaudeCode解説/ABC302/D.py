N, M, D = map(int, input().split())
A = sorted(map(int, input().split()))
B = sorted(map(int, input().split()))
ans = -1
while A and B:
    if abs(A[-1] - B[-1]) <= D:
        ans = A[-1] + B[-1]
        break
    if A[-1] > B[-1]:
        A.pop()
    else:
        B.pop()
print(ans)
