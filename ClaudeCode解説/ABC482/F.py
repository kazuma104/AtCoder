def main():
    N, M = map(int, input().split())
    factors = []
    x = N
    p = 2
    while p * p <= x:
        if x % p == 0:
            a = 0
            while x % p == 0:
                x //= p
                a += 1
            factors.append((p, a))
        p += 1 if p == 2 else 2
    if x > 1:
        factors.append((x, 1))
    INF = 1 << 60
    d = [INF] * M
    d[1 % M] = 0
    for p, a in factors:
        L = 0
        block = 1  # p の L 乗。block の倍数が、輪の上の点
        while M // block % p == 0:
            block *= p
            L += 1
        step = p % M
        new = d[:]
        entry = {}  # 輪に入る場所と回数ごとの、d の最小
        if L:
            for x in range(M):
                t = d[x]
                if t == INF or x % block == 0:
                    continue
                y = x
                for e in range(1, L + 1):
                    y = y * step % M
                    if y % block == 0:
                        key = y * 20 + e
                        if t < entry.get(key, INF):
                            entry[key] = t
                        break
                    s = (e + a - 1) // a
                    if s < t:
                        s = t
                    if s < new[y]:
                        new[y] = s
        seen = [False] * M
        for start in range(0, M, block):
            if seen[start]:
                continue
            cycle = []
            x = start
            while not seen[x]:
                seen[x] = True
                cycle.append(x)
                x = x * step % M
            at, value = [], []  # 候補の出発した時刻と d
            head = 0
            now = 0
            for _ in range(2):
                for x in cycle:
                    for e in range(L, -1, -1):
                        t = entry.get(x * 20 + e, INF) if e else d[x]
                        if t == INF:
                            continue
                        i = now - e
                        kept = []  # i より後に出発した候補
                        while len(at) > head and at[-1] > i:
                            kept.append((at.pop(), value.pop()))
                        if not kept or kept[-1][1] > t:
                            while len(at) > head and value[-1] >= t:
                                at.pop()
                                value.pop()
                            at.append(i)
                            value.append(t)
                        while kept:
                            i, t = kept.pop()
                            at.append(i)
                            value.append(t)
                    if len(at) > head:
                        s = (now - at[head] + a - 1) // a
                        while head + 1 < len(at) and s >= value[head + 1]:
                            head += 1
                            s = (now - at[head] + a - 1) // a
                        if s < value[head]:
                            s = value[head]
                        if s < new[x]:
                            new[x] = s
                    now += 1
        d = new
    print("\n".join([str(max(t, 1)) if t < INF else "-1" for t in d]))


main()
