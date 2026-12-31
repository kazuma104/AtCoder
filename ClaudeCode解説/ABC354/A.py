H = int(input())
h = 0
day = 0
while h <= H:
    h += 2 ** day
    day += 1
print(day)
