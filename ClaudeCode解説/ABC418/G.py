def main():
    N = int(input())
    T = [int(c) for c in input()]
    SHORT, SUFFIX = 4, 5
    for q in range(16):
        op = [q >> 3 & 1, q >> 2 & 1, q >> 1 & 1, q & 1]
        # result[n][m] = 長さ n、2 進数で m の文字列から作れる文字の集合（1: 0 だけ、2: 1 だけ、3: 両方）
        result = [[0], [1, 2]]
        for n in range(2, SHORT + SUFFIX + 1):
            row = []
            for m in range(1 << n):
                can = 0
                for k in range(1, n):
                    left = result[k][m >> (n - k)]
                    right = result[n - k][m & (1 << (n - k)) - 1]
                    for x in range(2):
                        for y in range(2):
                            if left >> x & 1 and right >> y & 1:
                                can |= 1 << op[2 * x + y]
                row.append(can)
            result.append(row)

        def signature(n, m):  # 後ろに何を付けたら 1 にできるかの列
            return tuple(
                result[n + k][m << k | w] >> 1 & 1
                for k in range(SUFFIX + 1)
                for w in range(1 << k)
            )

        # 状態を、空の文字列から順に見つける
        words = [(0, 0)]
        number = {signature(0, 0): 0}
        go = []
        for n, m in words:
            for c in range(2):
                s = signature(n + 1, 2 * m + c)
                if s not in number:
                    number[s] = len(words)
                    words.append((n + 1, 2 * m + c))
                go.append(number[s])
        good = [result[n][m] >> 1 & 1 for n, m in words]
        size = len(words)
        # T を読む
        count = [0] * size
        first = [N] * size  # その状態にいる、一番左の始まり
        longest = -1
        total = 0
        for i in range(N):
            count[0] += 1
            if first[0] > i:
                first[0] = i
            new_count = [0] * size
            new_first = [N] * size
            c = T[i]
            for s in range(size):
                if count[s]:
                    t = go[2 * s + c]
                    new_count[t] += count[s]
                    if first[s] < new_first[t]:
                        new_first[t] = first[s]
            count, first = new_count, new_first
            for s in range(size):
                if good[s] and count[s]:
                    total += count[s]
                    if i + 1 - first[s] > longest:
                        longest = i + 1 - first[s]
        print(longest, total)


main()
