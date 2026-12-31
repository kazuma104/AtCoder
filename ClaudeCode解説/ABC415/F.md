# ABC415 F - Max Combo

[問題ページ](https://atcoder.jp/contests/abc415/tasks/abc415_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：左はし・右はし・全体の、続く長さを持つセグメント木**

## 問題の要約

文字列 S に、「i 文字目を変える」「l〜r 文字目の中で、同じ文字が続く最大の長さを答える」を Q 回行ってください。

- N, Q ≤ 5×10^5

## 考え方

**セグメント木**の区間ごとに、次の3つを持ちます。

- `left` = 左はしから、同じ文字が続く長さ
- `right` = 右はしから、同じ文字が続く長さ
- `best` = 区間の中の、続く長さの最大

2つの区間をつなぐとき、つなぎ目の文字が同じなら、`左の right + 右の left` の続きができます。

- best = 左の best、右の best、つなぎ目の続き、の最大
- left = 左の left。左の区間が全部同じ文字で、つなぎ目も同じなら、右の left も加える
- right も同じように

質問のときは、区間を**左から順に**つないでいきます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
8 5
babaacca
2 4 7
1 5 c
2 4 7
1 5 a
2 3 6
```

出力
```text
2
3
2
```

最初の 4〜7 文字目は aacc で 2、5 文字目を c にすると accc で 3 です。

## コード

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    N, Q = int(data[0]), int(data[1])
    S = list(data[2])
    size = 1
    while size < N:
        size *= 2
    S += [0] * (size - N)
    left = [1] * (2 * size)
    right = [1] * (2 * size)
    best = [1] * (2 * size)

    def update(v, half, m):  # m は、右の区間の最初の場所
        a, b = 2 * v, 2 * v + 1
        x, y = best[a], best[b]
        if y > x:
            x = y
        l, r = left[a], right[b]
        if S[m - 1] == S[m]:
            y = right[a] + left[b]
            if y > x:
                x = y
            if l == half:
                l += left[b]
            if r == half:
                r += right[a]
        best[v] = x
        left[v] = l
        right[v] = r

    half = 1
    start = size // 2
    while start:
        for v in range(start, 2 * start):
            update(v, half, (v - start) * 2 * half + half)
        half *= 2
        start //= 2
    out = []
    p = 3
    for _ in range(Q):
        if data[p] == b"1":
            i = int(data[p + 1]) - 1
            S[i] = data[p + 2][0]
            v = (i + size) >> 1
            half = 1
            while v:
                update(v, half, i // (2 * half) * 2 * half + half)
                v >>= 1
                half *= 2
        else:
            l, r = int(data[p + 1]) - 1, int(data[p + 2])
            # 左から順に、できるだけ大きい区間をつないでいく
            now = 0  # 今までの右はしから続く長さ
            ans = 0
            while l < r:
                v = l + size
                length = 1
                while v & 1 == 0 and l + 2 * length <= r:
                    v >>= 1
                    length *= 2
                if now and S[l - 1] == S[l]:
                    x = now + left[v]
                    if x > ans:
                        ans = x
                    if right[v] == length:
                        now += length
                    else:
                        now = right[v]
                else:
                    now = right[v]
                if best[v] > ans:
                    ans = best[v]
                l += length
            out.append(ans)
        p += 3
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + Q log N)

## 間違えやすいところ

- 区間が全部同じ文字のときだけ、left や right が隣の区間までのびます。

## 覚えておきたいこと

「続く長さの最大」は、**左はし・右はし・全体の最大**の3つを持つセグメント木。
