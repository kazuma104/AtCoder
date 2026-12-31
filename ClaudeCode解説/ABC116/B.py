x = int(input())
seen = set()
i = 1
while x not in seen:
    seen.add(x)
    if x % 2 == 0:
        x //= 2
    else:
        x = 3 * x + 1
    i += 1
print(i)
