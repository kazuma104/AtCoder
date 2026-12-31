S = input()
R = [S[i:] + S[:i] for i in range(len(S))]
print(min(R))
print(max(R))
