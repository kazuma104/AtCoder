N = int(input())
S = [1]
for n in range(2, N + 1):
    S = S + [n] + S
print(*S)
