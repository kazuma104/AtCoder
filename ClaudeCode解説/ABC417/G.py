import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    Q = data[0]
    TOP = 2 * 10**18
    n = Q + 2
    length = [1] * n
    light = [0] * n  # 軽い子
    light_at = [0] * n  # 軽い子が始まる場所
    heavy = [0] * n  # 重い子
    heavy_at = [0] * n
    jump = [0] * n  # 飛び先
    jump_at = [0] * n
    depth = [0] * n
    heavy[1] = jump[1] = 1
    out = []
    for i in range(2, n):
        a, b, x = data[3 * i - 5], data[3 * i - 4], data[3 * i - 3] - 1
        la, lb = length[a], length[b]
        total = la + lb
        if total > TOP:
            total = TOP
        length[i] = total
        if la >= lb:
            h, at = a, 0
            light[i], light_at[i] = b, la
        else:
            h, at = b, la
            light[i], light_at[i] = a, 0
        heavy[i] = h
        heavy_at[i] = at
        depth[i] = depth[h] + 1
        # 飛び先を決める
        j = jump[h]
        if depth[h] - depth[j] == depth[j] - depth[jump[j]]:
            jump[i] = jump[j]
            s = at + jump_at[h] + jump_at[j]
        else:
            jump[i] = h
            s = at
        jump_at[i] = s if s < TOP else TOP
        # x 文字目を探す
        v = i
        while v > 1:
            s = x - jump_at[v]
            if 0 <= s < length[jump[v]]:
                x = s
                v = jump[v]
                continue
            s = x - heavy_at[v]
            if 0 <= s < length[heavy[v]]:
                x = s
                v = heavy[v]
            else:
                x -= light_at[v]
                v = light[v]
        out.append(v)
    print("\n".join(map(str, out)))


main()
