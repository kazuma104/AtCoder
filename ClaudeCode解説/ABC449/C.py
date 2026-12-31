N, L, R = map(int, input().split())
S = input()
count = dict.fromkeys(S, 0)
ans = 0
for j in range(L, N):
    count[S[j - L]] += 1
    if j - R - 1 >= 0:
        count[S[j - R - 1]] -= 1
    ans += count[S[j]]
print(ans)
