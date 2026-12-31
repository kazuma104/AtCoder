N = int(input())
A = sorted(map(int, input().split()))
q, r = divmod(sum(A), N)
ans = 0
for i, a in enumerate(A):
    goal = q if i < N - r else q + 1
    ans += max(0, a - goal)
print(ans)
