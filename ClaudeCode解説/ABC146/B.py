N = int(input())
S = input()
L = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
print("".join(L[(L.index(c) + N) % 26] for c in S))
