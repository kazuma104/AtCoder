X, Y = map(int, input().split())
c = sum(a + b >= X or abs(a - b) >= Y for a in range(1, 7) for b in range(1, 7))
print(c / 36)
