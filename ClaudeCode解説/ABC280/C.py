S = input()
T = input()
i = 0
while i < len(S) and S[i] == T[i]:
    i += 1
print(i + 1)
