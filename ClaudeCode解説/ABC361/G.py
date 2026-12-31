import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    TOP = 200001
    stones = [[] for _ in range(TOP + 2)]  # stones[-1] は x = -1 の列
    for x, y in zip(data[1::2], data[2::2]):
        stones[x].append(y)
    low, high = [], []  # 区間の両はし
    parent = []

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    before = range(0)  # 1 つ前の列の区間の番号
    for x in range(-1, TOP + 1):
        first = len(low)
        y = -1
        for s in sorted(stones[x]) + [TOP + 1]:
            if y <= s - 1:
                parent.append(len(low))
                low.append(y)
                high.append(s - 1)
            y = s + 1
        now = range(first, len(low))
        i, j = before.start, first
        while i < before.stop and j < now.stop:
            if low[i] <= high[j] and low[j] <= high[i]:
                a, b = find(i), find(j)
                if a != b:
                    parent[b] = a
            if high[i] < high[j]:
                i += 1
            else:
                j += 1
        before = now
    outside = find(0)
    print(sum(high[i] - low[i] + 1 for i in range(len(low)) if find(i) != outside))


main()
