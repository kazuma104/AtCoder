for _ in range(int(input())):
    a, b, r, c, d, s = map(int, input().split())
    D = (a - c) ** 2 + (b - d) ** 2
    print("Yes" if (r - s) ** 2 <= D <= (r + s) ** 2 else "No")
