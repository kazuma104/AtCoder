N = int(input())
A = list(map(int, input().split()))
if 0 in A:
    print(0)
else:
    p = 1
    for a in A:
        p *= a
        if p > 10**18:
            p = -1
            break
    print(p)
