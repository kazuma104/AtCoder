import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = data[1:N + 1]
    Q = data[N + 1]
    WIDTH = max(1, int(N * 1.7 / Q**0.5))  # ブロックの大きさ
    # (ブロック, r, 番号) を1つの整数にまとめて並べる
    keys = []
    for i in range(Q):
        l = data[N + 2 + 2 * i] - 1
        r = data[N + 3 + 2 * i]
        block = l // WIDTH
        if block % 2 == 1:
            r = N - r  # 1つおきに r を大きい順にする
        keys.append((block * (N + 1) + r) * Q + i)
    keys.sort()

    odd = bytearray(N + 1)  # 色ごとに、人数が奇数なら 1
    ans = [0] * Q
    left = right = 0  # 今の範囲は left 〜 right-1
    pairs = 0
    for key in keys:
        i = key % Q
        l = data[N + 2 + 2 * i] - 1
        r = data[N + 3 + 2 * i]
        while left > l:  # 左に加える
            left -= 1
            c = A[left]
            x = odd[c]
            pairs += x
            odd[c] = 1 - x
        while right < r:  # 右に加える
            c = A[right]
            x = odd[c]
            pairs += x
            odd[c] = 1 - x
            right += 1
        while left < l:  # 左から除く
            c = A[left]
            x = 1 - odd[c]
            pairs -= x
            odd[c] = x
            left += 1
        while right > r:  # 右から除く
            right -= 1
            c = A[right]
            x = 1 - odd[c]
            pairs -= x
            odd[c] = x
        ans[i] = pairs
    print("\n".join(map(str, ans)))


main()
