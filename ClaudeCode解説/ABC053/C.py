x = int(input())

count = x // 11 * 2
rest = x % 11
if rest == 0:
    pass
elif rest <= 6:
    count += 1
else:
    count += 2
print(count)
