import sys
sys.setrecursionlimit(10**5)


def main():
    data = list(map(int, sys.stdin.read().split()))
    N = data[0]
    S = list(zip(data[1:1 + 2 * N:2], data[2:1 + 2 * N:2]))
    G = list(zip(data[1 + 2 * N::2], data[2 + 2 * N::2]))
    square = [[(x - a) ** 2 + (y - b) ** 2 for a, b in G] for x, y in S]
    # 人ごとに、近い順にボタンを並べておく
    near = [sorted(range(N), key=row.__getitem__) for row in square]

    def possible(limit):
        match = [-1] * N  # ボタン -> 人
        seen = [-1] * N

        def search(i, turn):
            row = square[i]
            for j in near[i]:
                if row[j] > limit:
                    break
                if seen[j] != turn:
                    seen[j] = turn
                    if match[j] < 0 or search(match[j], turn):
                        match[j] = i
                        return True
            return False

        return all(search(i, i) for i in range(N))

    values = sorted({d for row in square for d in row})
    low, high = -1, len(values) - 1  # low はできない、high はできる
    while high - low > 1:
        m = (low + high) // 2
        if possible(values[m]):
            high = m
        else:
            low = m
    print(values[high] ** 0.5)


main()
