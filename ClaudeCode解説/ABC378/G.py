def main():
    A, B, M = map(int, input().split())
    # フック長の公式
    top = bottom = 1
    for i in range(1, A * B + 1):
        top = top * i % M
    for i in range(B):
        for j in range(A):
            bottom = bottom * (A - j + B - i - 1) % M
    f = top * pow(bottom, -1, M) % M
    # 境界線を、下の行から順に、右へ進む（1）と上へ進む（0）で表す。
    # 0 番目のビットが、左下の始まり。マスを加えると、隣り合う (0, 1) が (1, 0) に変わる
    n = A + B
    full = (1 << n) - 1
    start = full ^ (1 << B) - 1  # 上へ B 回、右へ A 回（まだ何も入っていない）
    goal = (1 << A) - 1  # 右へ A 回、上へ B 回
    layer = {start: 1}
    for _ in range(A * B - 1):
        new = {}
        for s, x in layer.items():
            # ビット i が 0（上）、i+1 が 1（右）の場所
            can = ~s & s >> 1 & (1 << n - 1) - 1
            while can:
                low = can & -can
                can ^= low
                t = s ^ low ^ low << 1
                if t >> n - 2 == 2:  # 1 行目の長さが A - 1 なら、右上の角も入れる
                    t ^= 3 << n - 2
                y = new.get(t, 0) + x
                new[t] = y - M if y >= M else y
        layer = new
    print(f * layer.get(goal, 0) % M)


main()
