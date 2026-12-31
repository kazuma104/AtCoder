from functools import lru_cache


def main():
    N, M = map(int, input().split())
    rows = [input() for _ in range(N)]
    rows = [int(r.replace("#", "1").replace(".", "0"), 2) for r in rows]
    while rows[0] == 0:
        rows.pop(0)
    while rows[-1] == 0:
        rows.pop()

    @lru_cache(maxsize=None)
    def move(state, black):  # 次の行の並びを black にしたときの状態
        parent = list(range(M + 8))  # 0〜M-1 は新しいマス、M+g は前のグループ g

        def find(v):
            while parent[v] != v:
                v = parent[v]
            return v

        for j in range(M):
            if black >> j & 1:
                if state[j]:
                    parent[find(j)] = find(M + state[j])
                if j > 0 and black >> (j - 1) & 1:
                    parent[find(j)] = find(j - 1)
        name = {}
        new = tuple(
            name.setdefault(find(j), len(name) + 1) if black >> j & 1 else 0 for j in range(M)
        )
        for g in state:
            if g and find(M + g) not in name:
                return None  # つながらなくなったグループがある
        return new

    choices = [[b for b in range(1 << M) if b & r == r] for r in rows]
    dp = {}
    for b in choices[0]:
        dp[move((0,) * M, b)] = bin(b ^ rows[0]).count("1")
    for r, choice in zip(rows[1:], choices[1:]):
        costs = [(b, bin(b ^ r).count("1")) for b in choice]
        new = {}
        for state, total in dp.items():
            for b, cost in costs:
                to = move(state, b)
                if to is not None and total + cost < new.get(to, 10**9):
                    new[to] = total + cost
        dp = new
    print(min(cost for state, cost in dp.items() if max(state) == 1))


main()
