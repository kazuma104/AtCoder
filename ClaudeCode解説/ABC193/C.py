N = int(input())
powers = set()
a = 2
while a * a <= N:
    x = a * a
    while x <= N:
        powers.add(x)
        x *= a
    a += 1
print(N - len(powers))
