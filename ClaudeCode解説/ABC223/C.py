N = int(input())
fuses = [tuple(map(int, input().split())) for _ in range(N)]
time = sum(a / b for a, b in fuses) / 2
place = 0
for a, b in fuses:
    if time > a / b:  # 燃やしきる
        time -= a / b
        place += a
    else:
        place += time * b
        break
print(place)
