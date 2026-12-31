N = int(input())
P = [0, 0] + list(map(int, input().split()))
x = N
ans = 0
while x != 1:
    x = P[x]
    ans += 1
print(ans)
