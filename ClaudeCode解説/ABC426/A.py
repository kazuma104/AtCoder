V = ["Ocelot", "Serval", "Lynx"]
X, Y = input().split()
print("Yes" if V.index(X) >= V.index(Y) else "No")
