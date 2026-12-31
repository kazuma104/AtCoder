def main():
    MOD = 998244353
    N, L = map(int, input().split())
    go = [[-1] * 26]
    found = [0]  # その状態で見つかる文字列の集合
    for i in range(N):
        v = 0
        for c in input().strip():
            c = ord(c) - 97
            if go[v][c] < 0:
                go[v][c] = len(go)
                go.append([-1] * 26)
                found.append(0)
            v = go[v][c]
        found[v] |= 1 << i
    # 合わなくなったときのもどり先を、浅い順に計算する
    back = [0] * len(go)
    queue = []
    for c in range(26):
        if go[0][c] < 0:
            go[0][c] = 0
        else:
            queue.append(go[0][c])
    for v in queue:
        b = back[v]
        found[v] |= found[b]
        for c in range(26):
            u = go[v][c]
            if u < 0:
                go[v][c] = go[b][c]
            else:
                back[u] = go[b][c]
                queue.append(u)
    # 同じ移り先の文字をまとめる
    steps = []
    for v in range(len(go)):
        count = {}
        for u in go[v]:
            count[u] = count.get(u, 0) + 1
        steps.append([(u, found[u], k) for u, k in count.items()])
    full = (1 << N) - 1
    dp = [[0] * (full + 1) for _ in go]
    dp[0][0] = 1
    for _ in range(L):
        new = [[0] * (full + 1) for _ in go]
        for v in range(len(go)):
            for m in range(full + 1):
                x = dp[v][m]
                if x:
                    for u, f, k in steps[v]:
                        new[u][m | f] = (new[u][m | f] + x * k) % MOD
        dp = new
    print(sum(row[full] for row in dp) % MOD)


main()
