def main():
    N = int(input())
    A = list(map(int, input().split()))

    def best(points):
        take = skip = 0
        for p in points:
            take, skip = (take if take > skip else skip) + p, take
        return max(take, skip)

    ok, ng = 0.0, 10.0**9 + 1
    for _ in range(45):
        x = (ok + ng) / 2
        if best([a - x for a in A]) >= 0:
            ok = x
        else:
            ng = x
    print(ok)

    values = sorted(set(A))
    ok, ng = 0, len(values)
    while ng - ok > 1:
        middle = (ok + ng) // 2
        x = values[middle]
        if best([1 if a >= x else -1 for a in A]) > 0:
            ok = middle
        else:
            ng = middle
    print(values[ok])


main()
