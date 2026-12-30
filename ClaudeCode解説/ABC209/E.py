import sys
input = sys.stdin.readline

N = int(input())
number = {}


def index(s):
    if s not in number:
        number[s] = len(number)
    return number[s]


ends = []
edges = []
for _ in range(N):
    s = input().strip()
    a, b = index(s[:3]), index(s[-3:])
    edges.append((a, b))
    ends.append(b)

SIZE = len(number)
back = [[] for _ in range(SIZE)]  # 逆向きの辺
left = [0] * SIZE  # まだ決まっていない行き先の数
for a, b in edges:
    back[b].append(a)
    left[a] += 1

LOSE, WIN = 1, 2
result = [0] * SIZE
queue = [v for v in range(SIZE) if left[v] == 0]
for v in queue:
    result[v] = LOSE
for v in queue:
    for u in back[v]:
        if result[u]:
            continue
        if result[v] == LOSE:
            result[u] = WIN
            queue.append(u)
        else:
            left[u] -= 1
            if left[u] == 0:
                result[u] = LOSE
                queue.append(u)

names = {0: "Draw", LOSE: "Takahashi", WIN: "Aoki"}
for b in ends:
    print(names[result[b]])
