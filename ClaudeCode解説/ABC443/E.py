import sys


def main():
    data = sys.stdin.read().split()
    p = 1
    out = []
    table = str.maketrans(".#", "01")
    for _ in range(int(data[0])):
        N, C = int(data[p]), int(data[p + 1])
        rows = data[p + 2:p + 2 + N]
        p += 2 + N
        full = (1 << N) - 1
        reach = 1 << (N - C)  # 左はしの列を、一番上の桁にする
        wall = int(rows[N - 1].translate(table), 2)
        blocked = wall  # 一番下の行の壁は壊せない
        for row in reversed(rows[:N - 1]):
            wall = int(row.translate(table), 2)
            reach = (reach | reach << 1 | reach >> 1) & full
            reach &= ~(wall & blocked)
            blocked |= wall & ~reach
        out.append(bin(reach)[2:].zfill(N))
    print("\n".join(out))


main()
