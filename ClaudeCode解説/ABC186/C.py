N = int(input())
count = 0
for x in range(1, N + 1):
    if "7" not in str(x) and "7" not in oct(x):
        count += 1
print(count)
