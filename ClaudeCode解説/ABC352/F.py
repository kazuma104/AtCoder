def main():
    N, M = map(int, input().split())
    graph = [[] for _ in range(N)]
    for _ in range(M):
        a, b, c = map(int, input().split())
        graph[a - 1].append((b - 1, -c))
        graph[b - 1].append((a - 1, c))
    place = [None] * N  # グループの中での位置
    groups = []  # (人の一覧, 形)
    for s in range(N):
        if place[s] is not None:
            continue
        place[s] = 0
        people = [s]
        for v in people:
            for u, d in graph[v]:
                if place[u] is None:
                    place[u] = place[v] + d
                    people.append(u)
        low = min(place[v] for v in people)
        mask = 0
        for v in people:
            place[v] -= low
            mask |= 1 << place[v]
        groups.append((people, mask))
    full = (1 << N) - 1

    def extend(sets, mask):  # 今までの集合に、このグループを加える
        shifts = [mask << s for s in range(N) if mask << s <= full]
        return {S | m for S in sets for m in shifts if not S & m}

    front = [{0}]
    for _, mask in groups:
        front.append(extend(front[-1], mask))
    back = {0}
    ans = [-1] * N
    for g in range(len(groups) - 1, -1, -1):
        people, mask = groups[g]
        possible = []
        for s in range(N):
            m = mask << s
            if m <= full and any(not S & m and full ^ S ^ m in back for S in front[g]):
                possible.append(s)
        if len(possible) == 1:
            for v in people:
                ans[v] = place[v] + possible[0] + 1
        back = extend(back, mask)
    print(*ans)


main()
