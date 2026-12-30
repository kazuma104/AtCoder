r1, c1 = map(int, input().split())
r2, c2 = map(int, input().split())
r, c = r2 - r1, c2 - c1

if r == c == 0:
    print(0)
elif abs(r) == abs(c) or abs(r) + abs(c) <= 3:
    print(1)
elif (r + c) % 2 == 0 or abs(r) + abs(c) <= 6 or abs(r + c) <= 3 or abs(r - c) <= 3:
    print(2)
else:
    print(3)
