import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W, Y = data[:3]
    w = W + 2  # まわりを 1 マス囲む
    height = [0] * w
    for i in range(H):
        height += [0] + data[3 + i * W:3 + (i + 1) * W] + [0]
    height += [0] * w
    seen = [h == 0 for h in height]  # 海に触れたか
    boxes = [[] for _ in range(10**5 + 1)]
    for i in range(1, H + 1):
        for j in range(1, W + 1):
            if i in (1, H) or j in (1, W):
                v = i * w + j
                seen[v] = True
                boxes[height[v]].append(v)
    rest = H * W
    out = []
    for y in range(1, Y + 1):
        box = boxes[y]
        for v in box:
            for u in (v + 1, v - 1, v + w, v - w):
                if not seen[u]:
                    seen[u] = True
                    if height[u] > y:
                        boxes[height[u]].append(u)
                    else:
                        box.append(u)
        rest -= len(box)
        out.append(rest)
    print("\n".join(map(str, out)))


main()
