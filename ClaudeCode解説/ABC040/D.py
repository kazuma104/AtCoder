import sys
input = sys.stdin.readline

N, M = map(int, input().split())
roads = []
for _ in range(M):
    a, b, y = map(int, input().split())
    roads.append((y, a, b))
roads.sort()  # 新しい道路を後ろから取り出す

Q = int(input())
questions = []
for i in range(Q):
    v, w = map(int, input().split())
    questions.append((w, v, i))
questions.sort(reverse=True)

parent = list(range(N + 1))
size = [1] * (N + 1)


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


ans = [0] * Q
for w, v, i in questions:
    while roads and roads[-1][0] > w:
        _, a, b = roads.pop()
        a, b = find(a), find(b)
        if a != b:
            if size[a] < size[b]:
                a, b = b, a
            parent[b] = a
            size[a] += size[b]
    ans[i] = size[find(v)]

print("\n".join(map(str, ans)))
