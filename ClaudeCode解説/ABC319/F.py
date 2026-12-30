from heapq import heappush, heappop


def main():
    N = int(input())
    children = [[] for _ in range(N)]
    info = [None]
    potion = {}  # 薬の頂点 → 番号
    for i in range(1, N):
        p, t, s, g = map(int, input().split())
        children[p - 1].append(i)
        info.append((t, s, g))
        if t == 2:
            potion[i] = len(potion)
    K = len(potion)
    best = [None] * (1 << K)  # (強さ, 訪れた頂点)
    best[0] = (1, [0])
    for S in range(1 << K):
        if best[S] is None:
            continue
        power, visited = best[S]
        visited = list(visited)
        inside = set(visited)
        enemies, potions = [], []

        def open_children(v):
            for u in children[v]:
                if u not in inside:
                    if info[u][0] == 1:
                        heappush(enemies, (info[u][1], u))
                    else:
                        potions.append(u)

        for v in visited:
            open_children(v)
        while enemies and enemies[0][0] <= power:
            u = heappop(enemies)[1]
            power += info[u][2]
            visited.append(u)
            inside.add(u)
            open_children(u)
        if S == (1 << K) - 1:
            print("Yes" if len(visited) == N else "No")
            return
        for u in potions:
            T = S | 1 << potion[u]
            x = power * info[u][2]
            if best[T] is None or best[T][0] < x:
                best[T] = (x, visited + [u])
    print("No")


main()
