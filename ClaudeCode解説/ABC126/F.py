M, K = map(int, input().split())
size = 1 << M

if K >= size:
    print(-1)
elif M == 1:
    if K == 0:
        print(0, 0, 1, 1)
    else:
        print(-1)
else:
    others = [x for x in range(size) if x != K]
    print(*others, K, *reversed(others), K)
