A, B, C, D = map(int, input().split())
gain = C * D - B
if gain <= 0:
    print(-1)
else:
    print((A + gain - 1) // gain)
