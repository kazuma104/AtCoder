def main():
    N, H, W = map(int, input().split())
    full = (1 << H * W) - 1
    tiles = []
    for _ in range(N):
        a, b = map(int, input().split())
        shapes = []
        for h, w in {(a, b), (b, a)}:
            if h <= H and w <= W:
                bits = 0
                for i in range(h):
                    bits |= ((1 << w) - 1) << i * W
                shapes.append((w, bits))
        tiles.append(shapes)

    def search(board, used):
        if board == full:
            return True
        empty = full ^ board
        p = (empty & -empty).bit_length() - 1  # 一番小さい番号の空きマス
        room = W - p % W  # 右のはしまでのマスの数
        for k in range(N):
            if not used >> k & 1:
                for w, bits in tiles[k]:
                    t = bits << p
                    if w <= room and t <= full and not board & t:
                        if search(board | t, used | 1 << k):
                            return True
        return False

    print("Yes" if search(0, 0) else "No")


main()
