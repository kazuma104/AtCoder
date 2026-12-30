def main():
    N, M, K = map(int, input().split())
    MOD = 998244353
    near = [set() for _ in range(N)]
    for _ in range(M):
        u, v = map(int, input().split())
        near[u - 1].add(v - 1)
        near[v - 1].add(u - 1)

    rest = set(range(N))  # まだ数を書いていない頂点
    border = []  # 境目の頂点
    states = {(): 1}  # 境目の頂点ごとの、グループの番号
    while rest:
        # 書いた後の境目が一番少なくなる頂点を選ぶ
        def size_after(v):
            left = rest - {v}
            return sum(1 for u in border + [v] if near[u] & left)

        v = min(rest, key=size_after)
        rest.discard(v)
        keep = [i for i, u in enumerate(border + [v]) if near[u] & rest]
        new = {}
        for groups, ways in states.items():
            kinds = max(groups, default=-1) + 1
            bad = {g for g, u in zip(groups, border) if u in near[v]}
            for g in range(kinds + 1):
                if g in bad:
                    continue
                w = ways * (K - kinds) % MOD if g == kinds else ways
                if w == 0:
                    continue
                full = groups + (g,)
                # グループの番号を、出てくる順に付け直す
                name = {}
                key = tuple(name.setdefault(full[i], len(name)) for i in keep)
                new[key] = (new.get(key, 0) + w) % MOD
        border = [(border + [v])[i] for i in keep]
        states = new
    print(sum(states.values()) % MOD)


main()
