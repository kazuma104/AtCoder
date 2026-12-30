def main():
    N = int(input())
    S = input()
    T = input()
    L = len(S)
    places = {}
    before = {}
    for c in set(T):
        if c not in S:
            print(0)
            return
        row = [0] * (L + 1)
        where = []
        for i, x in enumerate(S):
            row[i] = len(where)
            if x == c:
                where.append(i + 1)
        row[L] = len(where)
        places[c] = where
        before[c] = row
    letters = [(before[c], places[c], len(places[c])) for c in T]

    def possible(k):
        turn = 0  # 終わった周の数
        p = 0  # 今の周で使った文字数
        for row, where, m in letters:
            q, r = divmod(row[p] + k - 1, m)
            turn += q
            p = where[r]
        return turn < N

    low, high = 0, N * L // len(T) + 1
    while high - low > 1:
        k = (low + high) // 2
        if possible(k):
            low = k
        else:
            high = k
    print(low)


main()
