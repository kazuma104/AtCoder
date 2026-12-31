N, X = map(int, input().split())
for a in map(int, input().split()):
    if a < X:
        X = a
        print(1)
    else:
        print(0)
