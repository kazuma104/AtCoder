N = int(input())
T = input()
A = input()
print("Yes" if any(t == a == "o" for t, a in zip(T, A)) else "No")
