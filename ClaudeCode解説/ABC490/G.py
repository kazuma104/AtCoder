import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    people = [[] for _ in range(9)]
    for x, c in zip(data[1::2], data[2::2]):
        people[c].append(x)
    Y = []
    for xs in people:
        if xs:
            xs.sort()
            Y.append([x - k + N for k, x in enumerate(xs)])  # マイナスにならないように N を足す
    C = len(Y)
    size = [len(y) for y in Y]
    total = []  # 先頭からの合計
    table = []  # 大きく区切った場所ごとの、それより小さい個数
    SHIFT = 13
    top = (10**9 + N >> SHIFT) + 2
    for y in Y:
        s = [0]
        for a in y:
            s.append(s[-1] + a)
        total.append(s)
        t = [0] * (top + 1)
        for a in y:
            t[(a >> SHIFT) + 1] += 1
        for i in range(top):
            t[i + 1] += t[i]
        table.append(t)

    def count(c, x):  # 色 c の中で、x 以下の個数
        if x < 0:
            return 0
        i = x >> SHIFT
        if i >= top:
            return size[c]
        t = table[c]
        low, high = t[i], t[i + 1]
        y = Y[c]
        while low < high:
            mid = (low + high) >> 1
            if y[mid] <= x:
                low = mid + 1
            else:
                high = mid
        return low

    def cost(group, t):  # group は（色、off）のリスト
        result = 0
        for c, off in group:
            x = t + off
            k = count(c, x)
            s = total[c]
            result += x * k - s[k] + s[-1] - s[k] - x * (size[c] - k)
        return result

    middle = [y[(len(y) - 1) // 2] for y in Y]
    alone = [cost([(c, 0)], middle[c]) for c in range(C)]
    colors = sorted(range(C), key=middle.__getitem__)
    best = [1 << 60]

    def search(used, off, blocks, now, rest):
        # blocks は、かたまり（t、人数、group、コスト）のリスト
        if len(blocks) and used == (1 << C) - 1:
            best[0] = min(best[0], now)
            return
        for c in colors:
            if used >> c & 1:
                continue
            t, n, group, w = middle[c] - off, size[c], [(c, off)], alone[c]
            left = len(blocks)
            z = now
            while left and blocks[left - 1][0] > t:
                left -= 1
                t2, n2, group2, w2 = blocks[left]
                z -= w2
                n += n2
                group = group2 + group
                low, high = t - 1, t2  # low では足りず、high では足りる
                while high - low > 1:
                    mid = (low + high) >> 1
                    k = 0
                    for d, o in group:
                        k += count(d, mid + o)
                    if 2 * k >= n:
                        high = mid
                    else:
                        low = mid
                t = high
                w = cost(group, t)
            z += w
            if z + rest - alone[c] < best[0]:
                search(used | 1 << c, off + size[c], blocks[:left] + [(t, n, group, w)], z, rest - alone[c])

    search(0, 0, [], 0, sum(alone))
    print(best[0])


main()
