import numpy as np


def main():
    V1, V2, V3 = map(int, input().split())
    if V1 + 2 * V2 + 3 * V3 != 3 * 343:
        print("No")
        return
    p = np.arange(-7, 8)  # 3 つ目の位置（1 つの座標）
    # 2 つ目の位置 a ごとに、3 つ目の位置を動かしたときの重なりの長さ
    with_first = np.maximum(0, 7 - abs(p))
    with_second = [np.maximum(0, 7 - abs(p - a)) for a in range(8)]
    all_three = [np.maximum(0, np.minimum(p, 0) + 7 - np.maximum(p, a)) for a in range(8)]

    def volume(x, y, z):  # 3 つの座標の長さの積の表
        return x[:, None, None] * y[None, :, None] * z[None, None, :]

    first = volume(with_first, with_first, with_first)
    for a in range(8):
        for b in range(8):
            for c in range(8):
                three = volume(all_three[a], all_three[b], all_three[c])
                two = first + volume(with_second[a], with_second[b], with_second[c])
                two = two + (7 - a) * (7 - b) * (7 - c) - 3 * three
                found = np.argwhere((three == V3) & (two == V2))
                if len(found):
                    x, y, z = (found[0] - 7).tolist()
                    print("Yes")
                    print(0, 0, 0, a, b, c, x, y, z)
                    return
    print("No")


main()
