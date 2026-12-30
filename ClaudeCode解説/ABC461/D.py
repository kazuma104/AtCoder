def main():
    H, W, K = map(int, input().split())
    # total[i][j] = 上から i 行、左から j 列の合計
    total = [[0] * (W + 1)]
    for _ in range(H):
        row = [0]
        s = 0
        for c, up in zip(input(), total[-1][1:]):
            s += c == "1"
            row.append(up + s)
        total.append(row)
    count = [0] * (H * W + 1)
    ans = 0
    for i in range(H):
        top = total[i]
        for k in range(i + 1, H + 1):
            bottom = total[k]
            for j in range(W + 1):
                s = bottom[j] - top[j]
                if s >= K:
                    ans += count[s - K]
                count[s] += 1
            for j in range(W + 1):
                count[bottom[j] - top[j]] = 0
    print(ans)


main()
