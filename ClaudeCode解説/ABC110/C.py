S = input()
T = input()
pairs = set(zip(S, T))
print("Yes" if len(pairs) == len(set(S)) == len(set(T)) else "No")
