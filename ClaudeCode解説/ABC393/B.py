S = input()
n = len(S)
ans = 0
for i in range(n):
    for d in range(1, n):
        if i + 2 * d < n and S[i] == "A" and S[i + d] == "B" and S[i + 2 * d] == "C":
            ans += 1
print(ans)
