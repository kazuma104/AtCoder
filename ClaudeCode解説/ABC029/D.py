N = int(input())

ans = 0
place = 1  # 今調べている位(1, 10, 100, ...)
while place <= N:
    upper = N // (place * 10)
    digit = N // place % 10
    lower = N % place
    ans += upper * place
    if digit == 1:
        ans += lower + 1
    elif digit >= 2:
        ans += place
    place *= 10
print(ans)
