N, M = map(int, input().split())
fire = set(map(int, input().split()))
ans = [0] * (N + 1)
for i in range(N - 1, 0, -1):
    if i not in fire:
        ans[i] = ans[i + 1] + 1
print("\n".join(map(str, ans[1:])))
