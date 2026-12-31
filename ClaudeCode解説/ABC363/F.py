def solve(n):
    s = str(n)
    if "0" not in s and s == s[::-1]:
        return s
    x = 2
    while x * x <= n:
        if n % x == 0:
            t = str(x)
            if "0" not in t:
                y = int(t[::-1])
                if n // x % y == 0:
                    middle = solve(n // x // y)
                    if middle != "":
                        return t + "*" + middle + "*" + t[::-1]
        x += 1
    return ""


N = int(input())
print(solve(N) or -1)
