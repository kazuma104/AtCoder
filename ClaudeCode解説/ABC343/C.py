N = int(input())
x = 1
ans = 1
while x**3 <= N:
    s = str(x**3)
    if s == s[::-1]:
        ans = x**3
    x += 1
print(ans)
