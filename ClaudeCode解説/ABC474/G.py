def main():
    out = []
    for _ in range(int(input())):
        N, K = map(int, input().split())
        if N % 2 == 0 or K % 2 == 1 or not N - 1 <= K <= (N * N - 1) // 2:
            out.append("No")
            continue
        H = W = N
        path = []
        while H > 1 and W > 1:
            if K >= 2 * (W - 1):  # 上の 2 行を使う
                path.append("R" * (W - 1) + "D" + "L" * (W - 1) + "D")
                K -= W - 1
                H -= 2
            else:  # 左の 2 列を使う
                path.append("D" * (H - 1) + "R" + "U" * (H - 1) + "R")
                K -= 2
                W -= 2
        path.append("R" * (W - 1) + "D" * (H - 1))
        out.append("Yes")
        out.append("".join(path))
    print("\n".join(out))


main()
