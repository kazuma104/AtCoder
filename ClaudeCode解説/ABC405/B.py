N, M = map(int, input().split())
A = input().split()
ans = 0
while len(set(A)) == M:
    A.pop()
    ans += 1
print(ans)
