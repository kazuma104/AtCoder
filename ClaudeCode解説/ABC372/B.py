M = int(input())
ans = []
i = 0
while M > 0:
    ans += [i] * (M % 3)
    M //= 3
    i += 1
print(len(ans))
print(*ans)
