N = int(input())
S = input()
T = input()


def solve():
    if S == T:
        return 0
    to = {}
    for x, y in set(zip(S, T)):
        if x in to:
            return -1
        to[x] = y
    if len(set(to.values())) == 26:
        return -1
    ans = sum(1 for x in to if to[x] != x)
    incoming = {}
    for x in to:
        incoming[to[x]] = incoming.get(to[x], 0) + 1
    # 外から入ってこない輪を数える
    seen = set()
    for s in to:
        path = []
        v = s
        while v in to and v not in seen:
            seen.add(v)
            path.append(v)
            v = to[v]
        if v in path:
            cycle = path[path.index(v):]
            if len(cycle) > 1 and all(incoming[c] == 1 for c in cycle):
                ans += 1
    return ans


print(solve())
