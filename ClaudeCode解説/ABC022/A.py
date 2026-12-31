N, S, T = map(int, input().split())
W = int(input())
ans = int(S <= W <= T)
for _ in range(N - 1):
    W += int(input())
    ans += S <= W <= T
print(ans)
