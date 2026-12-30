import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    pos = 1
    queries = []
    for _ in range(data[0]):
        if data[pos] == 3:
            queries.append((3, 0))
            pos += 1
        else:
            queries.append((data[pos], data[pos + 1]))
            pos += 2
    values = sorted({x for t, x in queries if t != 3})
    place = {x: i for i, x in enumerate(values)}
    size = 1
    while size < len(values):
        size *= 2
    INF = 1 << 60
    low = [-1] * (2 * size)  # -1 は、数がないこと
    high = [-1] * (2 * size)
    best = [INF] * (2 * size)
    count = [0] * size
    out = []
    for t, x in queries:
        if t == 3:
            out.append(best[1])
            continue
        i = place[x]
        count[i] += 1 if t == 1 else -1
        v = i + size
        low[v] = high[v] = x if count[i] else -1
        best[v] = 0 if count[i] >= 2 else INF
        v >>= 1
        while v:
            a, b = 2 * v, 2 * v + 1
            if low[a] < 0:
                low[v], high[v], best[v] = low[b], high[b], best[b]
            elif low[b] < 0:
                low[v], high[v], best[v] = low[a], high[a], best[a]
            else:
                low[v], high[v] = low[a], high[b]
                best[v] = min(best[a], best[b], high[a] ^ low[b])
            v >>= 1
    print("\n".join(map(str, out)))


main()
