def placements(P):  # 置き方を 16 ビットの整数にしたもの
    result = set()
    for _ in range(4):
        P = ["".join(c) for c in zip(*P[::-1])]  # 90 度回す
        cells = [(i, j) for i in range(4) for j in range(4) if P[i][j] == "#"]
        for di in range(-3, 4):
            for dj in range(-3, 4):
                bits = 0
                for i, j in cells:
                    if not (0 <= i + di < 4 and 0 <= j + dj < 4):
                        break
                    bits |= 1 << (4 * (i + di) + j + dj)
                else:
                    result.add(bits)
    return result


A, B, C = (placements([input() for _ in range(4)]) for _ in range(3))
FULL = (1 << 16) - 1
ok = any(a & b == 0 and FULL ^ a ^ b in C for a in A for b in B)
print("Yes" if ok else "No")
