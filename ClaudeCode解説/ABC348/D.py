def main():
    H, W = map(int, input().split())
    w = W + 2  # まわりを壁で囲んで 1 列にする
    A = "#" * w + "".join("#" + input() + "#" for _ in range(H)) + "#" * w
    energy = [0] * len(A)  # その場所の薬
    for _ in range(int(input())):
        r, c, e = map(int, input().split())
        energy[r * w + c] = e
    start, goal = A.index("S"), A.index("T")
    used = {start}  # 使うことにした薬の場所
    stack = [start]
    while stack:
        s = stack.pop()
        dist = [-1] * len(A)
        dist[s] = 0
        queue = [s]
        for v in queue:
            if v == goal:
                print("Yes")
                return
            if energy[v] and v not in used:
                used.add(v)
                stack.append(v)
            if dist[v] == energy[s]:  # これ以上進めない
                continue
            for u in (v + 1, v - 1, v + w, v - w):
                if A[u] != "#" and dist[u] < 0:
                    dist[u] = dist[v] + 1
                    queue.append(u)
    print("No")


main()
