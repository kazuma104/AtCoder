N = int(input())
C = sorted(map(int, input().split()))
ans = 1
for i, c in enumerate(C):
    ans = ans * max(0, c - i) % (10**9 + 7)
print(ans)
