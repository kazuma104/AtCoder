S = [input() for _ in range(5)]
L = S + ["".join(c) for c in zip(*S)]
L.append("".join(S[i][i] for i in range(5)))
L.append("".join(S[i][4 - i] for i in range(5)))
print(min(t.count(".") for t in L))
