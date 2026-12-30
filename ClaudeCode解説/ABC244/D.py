S = input().split()
T = input().split()
different = sum(s != t for s, t in zip(S, T))
print("No" if different == 2 else "Yes")
