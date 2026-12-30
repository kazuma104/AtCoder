def main():
    data = open(0).read().split()
    S, K, W = data[0], int(data[1]), int(data[2])
    # 段階ごとの（長さ、向きごとの F の個数、回転）
    levels = [(1, [1, 0, 0, 0, 0, 0], 0)]
    for _ in range(K):
        size, count, turn = levels[-1]
        n, c, d = 0, [0] * 6, 0
        for x in S:
            if x == "F":
                n += size
                for i in range(6):
                    c[(d + i) % 6] += count[i]
                d = (d + turn) % 6
            else:
                n += 1
                d = (d + (1 if x == "L" else 5)) % 6
        levels.append((n, c, d))

    total = [0] * 6
    d = 0
    k = K
    while W:
        size, count, turn = levels[k]
        if size <= W:  # 全部入る（一番上がちょうどのとき）
            for i in range(6):
                total[(d + i) % 6] += count[i]
            break
        k -= 1
        size, count, turn = levels[k]
        for x in S:
            if W == 0:
                break
            if x != "F":
                W -= 1
                d = (d + (1 if x == "L" else 5)) % 6
            elif size <= W:
                W -= size
                for i in range(6):
                    total[(d + i) % 6] += count[i]
                d = (d + turn) % 6
            else:
                break  # この F の中へ下りる

    # 向かい合う 3 組を、どれも「差が t」になるようにそろえる
    pairs = [(total[0], total[3]), (total[4], total[1]), (total[2], total[5])]
    low = max(-q for p, q in pairs)
    high = min(p for p, q in pairs)
    best = 0
    for t in [low, high] + [p - q for p, q in pairs]:
        t = min(max(t, low), high)
        best = max(best, sum(min(2 * p - t, 2 * q + t) for p, q in pairs))
    print(sum(total) - best)


main()
