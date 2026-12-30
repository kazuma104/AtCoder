import sys
sys.setrecursionlimit(10000)

S = input()
N = len(S)
words = set()
for center in range(2 * N):  # 回文の真ん中を決めて広げる
    l = center // 2
    r = l + center % 2
    while l >= 0 and r < N and S[l] == S[r]:
        words.add(S[l:r + 1])
        l -= 1
        r += 1
words = list(words)
V = len(words)
graph = [[j for j in range(V) if i != j and words[i] in words[j]] for i in range(V)]

partner = [-1] * V  # 右側の頂点の相手


def search(v, seen):
    for to in graph[v]:
        if to not in seen:
            seen.add(to)
            if partner[to] < 0 or search(partner[to], seen):
                partner[to] = v
                return True
    return False


matching = sum(search(v, set()) for v in range(V))
print(V - matching)
