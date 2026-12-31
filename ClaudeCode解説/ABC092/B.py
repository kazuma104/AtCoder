N = int(input())
D, X = map(int, input().split())
ans = X
for _ in range(N):
    A = int(input())
    ans += 1 + (D - 1) // A
print(ans)
