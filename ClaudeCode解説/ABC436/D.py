import sys


def main():
    data = sys.stdin.read().split()
    H, W = int(data[0]), int(data[1])
    w = W + 2
    S = "#" * w + "".join("#" + row + "#" for row in data[2:]) + "#" * w
    places = {}
    for v, c in enumerate(S):
        if c != "#" and c != ".":
            places.setdefault(c, []).append(v)
    dist = [-1] * len(S)
    start, goal = w + 1, H * w + W
    dist[start] = 0
    queue = [start]
    for v in queue:
        if v == goal:
            break
        d = dist[v] + 1
        for u in (v - 1, v + 1, v - w, v + w):
            if dist[u] < 0 and S[u] != "#":
                dist[u] = d
                queue.append(u)
        c = S[v]
        if c in places:
            for u in places.pop(c):  # 1 回使ったら取り除く
                if dist[u] < 0:
                    dist[u] = d
                    queue.append(u)
    print(dist[goal])


main()
