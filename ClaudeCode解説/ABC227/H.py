from itertools import combinations

A = []
for _ in range(3):
    A += list(map(int, input().split()))
corner = [0, 2, 8, 6]  # 角のマス（時計回り）
side = [1, 5, 7, 3]  # 辺の中央のマス（時計回り）

# 辺の一覧：角→次の中央、角→前の中央、中央→真ん中
edges = [(corner[i], side[i]) for i in range(4)]
edges += [(corner[i], side[i - 1]) for i in range(4)]
edges += [(side[i], 4) for i in range(4)]


def is_tree(chosen):
    group = list(range(9))
    for e in chosen:
        a, b = edges[e]
        a, b = group[a], group[b]
        if a == b:
            return False
        group = [b if g == a else g for g in group]
    return True


def solve(low):
    # 辺 e を low[e] 回以上通る方法を探す。条件は x[a] <= x[b] + c（x[4] = 0）
    rules = []
    for i in range(4):
        full = 2 * A[corner[i]]
        rules.append((i, 4, full - low[4 + i]))
        rules.append((4, i, -low[i]))
        j = (i + 1) % 4
        rules.append((i, j, 2 * A[side[i]] - 2 * A[corner[j]] - low[8 + i]))
    x = [0] * 5
    for _ in range(6):
        changed = False
        for a, b, c in rules:
            if x[a] > x[b] + c:
                x[a] = x[b] + c
                changed = True
        if not changed:
            break
    else:
        return None
    x = [v - x[4] for v in x]
    times = x[:4] + [2 * A[corner[i]] - x[i] for i in range(4)]
    for i in range(4):
        times.append(2 * A[side[i]] - times[i] - times[4 + (i + 1) % 4])
    return times


answer = None
if sum(A[v] for v in side) == A[4] + sum(A[v] for v in corner):
    for chosen in combinations(range(12), 8):
        if is_tree(chosen):
            answer = solve([1 if e in chosen else 0 for e in range(12)])
            if answer:
                break
if not answer:
    print("NO")
else:
    count = {}
    for (a, b), t in zip(edges, answer):
        count[a, b] = count[b, a] = t
    # 一筆書き
    stack = [0]
    path = []
    while stack:
        v = stack[-1]
        for to in range(9):
            if count.get((v, to), 0) > 0:
                count[v, to] -= 1
                count[to, v] -= 1
                stack.append(to)
                break
        else:
            path.append(stack.pop())
    name = {1: "R", -1: "L", 3: "D", -3: "U"}
    print("".join(name[b - a] for a, b in zip(path, path[1:])))
