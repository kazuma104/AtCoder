def main():
    N = int(input())
    P = list(map(int, input().split()))
    I = list(map(int, input().split()))
    if P[0] != 1:
        print(-1)
        return
    place = [0] * (N + 1)  # 通りがけ順での場所
    for i, v in enumerate(I):
        place[v] = i
    left = [0] * (N + 1)
    right = [0] * (N + 1)
    stack = [(0, 0, N)]  # (P での始まり, I での始まり, 大きさ)
    while stack:
        p, i, size = stack.pop()
        v = P[p]
        k = place[v] - i  # 左の部分木の大きさ
        if k < 0 or k >= size:
            print(-1)
            return
        if k > 0:
            left[v] = P[p + 1]
            stack.append((p + 1, i, k))
        if size - k - 1 > 0:
            right[v] = P[p + 1 + k]
            stack.append((p + 1 + k, i + k + 1, size - k - 1))
    for v in range(1, N + 1):
        print(left[v], right[v])


main()
