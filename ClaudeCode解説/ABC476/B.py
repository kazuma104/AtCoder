N = int(input())
S = input()
T = input()
print("Yes" if all(t == "*" or s == t for s, t in zip(S, T)) else "No")
