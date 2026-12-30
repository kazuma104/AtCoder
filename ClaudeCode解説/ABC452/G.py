import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = data[1:]
    size = 2 * N + 10
    go = [0] * (10 * size)  # go[10 v + c] = 頂点 v から文字 c で行く先（0 はなし）
    link = [0] * size
    length = [0] * size
    count = 2  # 頂点 1 が最初の頂点
    last = 1

    def extend(last, c, count):
        q = go[10 * last + c]
        if q and length[q] == length[last] + 1:
            return q, count
        if not q:
            new = count
            count += 1
            length[new] = length[last] + 1
            p = last
            while p and not go[10 * p + c]:
                go[10 * p + c] = new
                p = link[p]
            if p == 0:
                link[new] = 1
                return new, count
            q = go[10 * p + c]
            if length[q] == length[p] + 1:
                link[new] = q
                return new, count
        else:
            new = 0
            p = last
        copy = count  # q を 2 つに分ける
        count += 1
        length[copy] = length[p] + 1
        for x in range(1, 10):
            go[10 * copy + x] = go[10 * q + x]
        link[copy] = link[q]
        link[q] = copy
        while p and go[10 * p + c] == q:
            go[10 * p + c] = copy
            p = link[p]
        if new:
            link[new] = copy
            return new, count
        return copy, count

    i = 0
    while i < N:
        v = A[i]
        j = i
        while j < N and A[j] == v:
            j += 1
        m = j - i
        i = j
        if m < v:
            last = 1
            continue
        last, count = extend(last, v, count)
        if m > v:  # ここで切って、次の文字列もこの文字から始める
            last, count = extend(1, v, count)
    print(sum([length[v] - length[link[v]] for v in range(2, count)]))


main()
