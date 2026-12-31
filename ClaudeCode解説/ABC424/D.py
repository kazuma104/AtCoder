import sys


def main():
    data = sys.stdin.read().split()
    ok = [r & (r >> 1) == 0 for r in range(128)]
    ones = [bin(r).count("1") for r in range(128)]
    p = 1
    for _ in range(int(data[0])):
        H, W = int(data[p]), int(data[p + 1])
        dp = {0: 0}  # 上に何もない行がある、と考える
        for i in range(H):
            row = int(data[p + 2 + i].replace("#", "1").replace(".", "0"), 2)
            total = ones[row]
            new = {}
            for q in range(1 << W):
                if q & ~row == 0:
                    new[q] = total - ones[q] + min(
                        [c for r, c in dp.items() if ok[r & q]]
                    )
            dp = new
        p += 2 + H
        print(min(dp.values()))


main()
