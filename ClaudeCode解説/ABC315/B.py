M = int(input())
D = list(map(int, input().split()))
x = (sum(D) + 1) // 2
for i, d in enumerate(D, 1):
    if x <= d:
        print(i, x)
        break
    x -= d
