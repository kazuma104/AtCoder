N = int(input())
count = 0
border = 1000
while border <= N:
    count += N - border + 1
    border *= 1000
print(count)
