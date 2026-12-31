N = int(input())
a = list(map(int, input().split()))
if sum(a) % N != 0:
    print(-1)
else:
    m = sum(a) // N
    total = 0
    bridges = 0
    for i in range(N - 1):
        total += a[i]
        if total != m * (i + 1):
            bridges += 1
    print(bridges)
