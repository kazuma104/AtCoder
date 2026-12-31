N = int(input())
A = sorted(map(int, input().split()), reverse=True)
ans = 0
while A[1] > 0:
    A[0] -= 1
    A[1] -= 1
    A.sort(reverse=True)
    ans += 1
print(ans)
