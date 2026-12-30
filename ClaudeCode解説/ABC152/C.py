N = int(input())
P = list(map(int, input().split()))
smallest = N + 1
count = 0
for p in P:
    if p <= smallest:
        count += 1
        smallest = p
print(count)
