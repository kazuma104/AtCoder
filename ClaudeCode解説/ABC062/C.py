H, W = map(int, input().split())


def best(h, w):
    # 1本目を横に切るときの、差の最小
    ans = h * w
    for i in range(1, h):
        first = i * w
        rest = h - i
        # 残りを縦に切る
        a = rest * (w // 2)
        b = rest * (w - w // 2)
        ans = min(ans, max(first, a, b) - min(first, a, b))
        # 残りを横に切る
        if rest >= 2:
            a = (rest // 2) * w
            b = (rest - rest // 2) * w
            ans = min(ans, max(first, a, b) - min(first, a, b))
    return ans


print(min(best(H, W), best(W, H)))
