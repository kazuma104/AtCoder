import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, K = data[0], data[1]
    X = data[2::2]
    Y = data[3::2]
    WIDTH = 1 << 31
    boxes = {}
    for i in range(N):
        boxes.setdefault((X[i] // K + 1) * WIDTH + Y[i] // K + 1, []).append(i)

    limit = K * K
    pairs = []
    for key, box in boxes.items():
        # 右、左下、下、右下の箱（反対側からは調べない）
        others = []
        for step in (1, WIDTH - 1, WIDTH, WIDTH + 1):
            if key + step in boxes:
                others += boxes[key + step]
        for k, p in enumerate(box):
            x, y = X[p], Y[p]
            for group in (box[k + 1:], others):
                for q in group:
                    if (x - X[q])**2 + (y - Y[q])**2 <= limit:
                        pairs.append((p, q) if p < q else (q, p))
    pairs.sort()
    print(len(pairs))
    print("\n".join(f"{p + 1} {q + 1}" for p, q in pairs))


main()
