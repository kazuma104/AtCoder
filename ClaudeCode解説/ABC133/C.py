L, R = map(int, input().split())
if R - L >= 2018:
    print(0)
else:
    print(min(i * j % 2019 for i in range(L, R) for j in range(i + 1, R + 1)))
