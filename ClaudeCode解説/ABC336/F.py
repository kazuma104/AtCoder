from operator import itemgetter


def main():
    H, W = map(int, input().split())
    start = []
    for _ in range(H):
        start += map(int, input().split())
    # 操作ごとに、「新しい i 番目には、前の何番目が来るか」の表を作る
    operations = []
    for x in range(2):
        for y in range(2):
            order = list(range(H * W))
            for i in range(H - 1):
                for j in range(W - 1):
                    a = (i + x) * W + j + y
                    b = (H - 2 - i + x) * W + W - 2 - j + y
                    order[a] = b
            operations.append(itemgetter(*order))

    def search(first):
        dist = {first: 0}
        now = [first]
        for d in range(1, 11):
            nxt = []
            for s in now:
                for op in operations:
                    t = bytes(op(s))
                    if t not in dist:
                        dist[t] = d
                        nxt.append(t)
            now = nxt
        return dist

    A = search(bytes(start))
    B = search(bytes(range(1, H * W + 1)))
    answers = [d + B[s] for s, d in A.items() if s in B]
    print(min(answers) if answers else -1)


main()
