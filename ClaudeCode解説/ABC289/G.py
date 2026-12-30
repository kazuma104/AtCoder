def main():
    N, M = map(int, input().split())
    B = sorted(map(int, input().split()), reverse=True)
    C = list(map(int, input().split()))
    lines = []  # (傾き, 切片)
    for k, b in enumerate(B, 1):
        c = k * b
        while len(lines) >= 2:
            a1, c1 = lines[-2]
            a2, c2 = lines[-1]
            # 真ん中の直線 (a2, c2) が一番上になる所がないなら捨てる
            if (c - c1) * (a2 - a1) >= (c2 - c1) * (k - a1):
                lines.pop()
            else:
                break
        lines.append((k, c))
    ans = [0] * M
    i = 0
    for j in sorted(range(M), key=C.__getitem__):
        x = C[j]
        while i + 1 < len(lines) and lines[i][0] * x + lines[i][1] <= lines[i + 1][0] * x + lines[i + 1][1]:
            i += 1
        ans[j] = lines[i][0] * x + lines[i][1]
    print(*ans)


main()
