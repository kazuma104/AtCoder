N, M = map(int, input().split())
used = {0}
for _ in range(N):
    L = int(input())
    X = list(map(int, input().split()))
    get = 0
    for x in X:
        if x not in used:
            get = x
            used.add(x)
            break
    print(get)
