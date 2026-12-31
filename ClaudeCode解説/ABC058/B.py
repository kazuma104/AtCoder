O = input()
E = input()
S = [""] * (len(O) + len(E))
S[::2] = O
S[1::2] = E
print("".join(S))
