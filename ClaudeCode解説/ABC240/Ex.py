from bisect import bisect_right


def main():
    N = int(input())
    S = input()
    MAX = 0
    while (MAX + 1) * (MAX + 2) // 2 <= N:
        MAX += 1

    best = [0]  # best[k] = k 個選んだときの、最後の右端の最小
    # (始まる場所のリスト（右から順）, 長さ)
    stack = [(list(range(N - 1, -1, -1)), 0)]
    while stack:
        starts, length = stack.pop()
        if length > 0:
            for l in starts:
                k = bisect_right(best, l)  # best[k-1] <= l
                r = l + length
                if k == len(best):
                    best.append(r)
                elif r < best[k]:
                    best[k] = r
        if length < MAX:
            zero = [l for l in starts if l + length < N and S[l + length] == "0"]
            one = [l for l in starts if l + length < N and S[l + length] == "1"]
            if one:
                stack.append((one, length + 1))
            if zero:  # 後に積んだ方が先に取り出される
                stack.append((zero, length + 1))
    print(len(best) - 1)


main()
