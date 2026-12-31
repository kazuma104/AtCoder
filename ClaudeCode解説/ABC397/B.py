S = "o" + input() + "i"
print(sum(S[i] == S[i + 1] for i in range(len(S) - 1)))
