MOD = 998244353
N = int(input())
Q = list(map(int, input().split()))
ans = 1
stack = []  # Q が大きい順になっている場所
for i in range(N):
    while stack and Q[stack[-1]] < Q[i]:
        stack.pop()
    if i > 0:
        first = stack[-1] if stack else 0
        ans = ans * (i - first) % MOD
    stack.append(i)
print(ans)
