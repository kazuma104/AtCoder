import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, state, M, F = data[:4]
    parent = [0, 0] + data[4:3 + M]
    for i in range(2, N + 1):
        if i > M:
            parent.append(state % (i - 1) + 1)
            state = (state * 1103515245 + 12345) & 2147483647
    color = [0] + data[3 + M:3 + 2 * M]
    for i in range(1, N + 1):
        if i > M:
            color.append(state % F + 1)
            state = (state * 1103515245 + 12345) & 2147483647

    size = [1] * (N + 1)
    for i in range(N, 1, -1):
        size[parent[i]] += size[i]
    heavy = [0] * (N + 1)  # 重い子
    size[0] = 0
    for i in range(2, N + 1):
        p = parent[i]
        if size[i] > size[heavy[p]]:
            heavy[p] = i
    # 重い子を先に回る順番での場所
    place = [0] * (N + 1)
    free = [0] * (N + 1)  # 重くない子を、次に置く場所
    line = [0] * N  # 場所 -> 色
    free[1] = 1 + size[heavy[1]]
    line[0] = color[1]
    for i in range(2, N + 1):
        p = parent[i]
        if heavy[p] == i:
            x = place[p] + 1
        else:
            x = free[p]
            free[p] = x + size[i]
        place[i] = x
        free[i] = x + 1 + size[heavy[i]]
        line[x] = color[i]

    count = [0] * (N + 1)
    ans = 0
    for top in range(1, N + 1):
        if top > 1 and heavy[parent[top]] == top:
            continue
        if size[top] == 1:
            ans += (1 ^ top) * (1 ^ top)
            continue
        path = []
        v = top
        while v:
            path.append(v)
            v = heavy[v]
        end = place[path[-1]] + 1  # 区間の右はし
        m = k = 0
        while path:
            v = path.pop()
            x = place[v]
            c = line[x]
            n = count[c] + 1
            count[c] = n
            if n > m:
                m, k = n, 1
            elif n == m:
                k += 1
            stop = x + size[v]
            while end < stop:
                c = line[end]
                n = count[c] + 1
                count[c] = n
                if n > m:
                    m, k = n, 1
                elif n == m:
                    k += 1
                end += 1
            ans += (m ^ v) * (k ^ v)
        for x in range(place[top], end):
            count[line[x]] = 0
        ans %= 998244353
    print(ans % 998244353)


main()
