x1, y1, x2, y2 = map(int, input().split())
answer = "No"
for dx in range(-2, 3):
    for dy in range(-2, 3):
        if dx * dx + dy * dy == 5:
            x, y = x1 + dx, y1 + dy
            if (x - x2)**2 + (y - y2)**2 == 5:
                answer = "Yes"
print(answer)
