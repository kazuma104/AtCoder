N, X = input().split()
j = "ABCDE".index(X)
print("Yes" if any([input()[j] == "o" for _ in range(int(N))]) else "No")
