R = int(input())
limit = 4 * R * R
j = R
ans = 0
for i in range(R):
    while j >= 0 and (2 * i + 1) ** 2 + (2 * j + 1) ** 2 > limit:
        j -= 1
    if j < 0:
        break
    column = 2 * j + 1
    ans += column if i == 0 else 2 * column
print(ans)
