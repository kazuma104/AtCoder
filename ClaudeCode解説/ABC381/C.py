N = int(input())
S = input()
best = 0
for i in range(N):
    if S[i] == "/":
        n = 0
        while i - n - 1 >= 0 and i + n + 1 < N and S[i - n - 1] == "1" and S[i + n + 1] == "2":
            n += 1
        best = max(best, 2 * n + 1)
print(best)
