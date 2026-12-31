from collections import deque

H, W = map(int, input().split())
S = [input() for _ in range(H)]


def farthest(si, sj):
    dist = {(si, sj): 0}
    queue = deque([(si, sj)])
    while queue:
        i, j = queue.popleft()
        d = dist[(i, j)]
        for ni, nj in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= ni < H and 0 <= nj < W and S[ni][nj] == "." and (ni, nj) not in dist:
                dist[(ni, nj)] = d + 1
                queue.append((ni, nj))
    return d  # 最後に取り出したマスが一番遠い


print(max(farthest(i, j) for i in range(H) for j in range(W) if S[i][j] == "."))
