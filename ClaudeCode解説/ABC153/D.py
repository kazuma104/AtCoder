H = int(input())
total = 0
monsters = 1
while H > 0:
    total += monsters
    monsters *= 2
    H //= 2
print(total)
