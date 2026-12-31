X = list(map(int, input()))
d = {(X[i + 1] - X[i]) % 10 for i in range(3)}
print("Weak" if d == {0} or d == {1} else "Strong")
