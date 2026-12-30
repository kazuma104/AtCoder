# ABC341 E - Alternating String

[問題ページ](https://atcoder.jp/contests/abc341/tasks/abc341_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：「隣と同じか」だけを見る**

## 問題の要約

0 と 1 の文字列 S に対して、「L〜R 文字目の 0 と 1 を反転する」「L〜R 文字目で、隣り合う文字が全部違うか答える」を Q 回行ってください。

- N, Q ≤ 5×10^5

## 考え方

場所 i（i 文字目と i+1 文字目の間）について、「同じなら 1、違えば 0」という列 D を考えます。

- L〜R を反転しても、範囲の中の隣同士は、両方反転するので、関係は変わりません。変わるのは、**端の2か所**（L−1 と L の間、R と R+1 の間）だけです。
- 質問は、「L〜R−1 の D の合計が 0 か」です。

だから、1か所の変更と、範囲の合計ができる **BIT** で計算できます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5 6
10100
2 1 3
2 1 5
1 1 4
2 1 5
1 3 3
2 2 4
```

出力
```text
Yes
No
Yes
No
```

1〜4 を反転すると 01010 になります。

## コード

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    N, Q = int(data[0]), int(data[1])
    S = data[2]
    same = [0] * (N + 1)  # 場所 1 〜 N-1
    bit = [0] * (N + 1)
    for i in range(1, N):
        same[i] = 1 if S[i - 1] == S[i] else 0
    for i in range(1, N + 1):
        bit[i] += same[i]
        j = i + (i & -i)
        if j <= N:
            bit[j] += bit[i]
    out = []
    for q in range(3, 3 + 3 * Q, 3):
        l, r = int(data[q + 1]), int(data[q + 2])
        if data[q] == b"1":
            for i in (l - 1, r):
                if 1 <= i < N:
                    x = 1 - 2 * same[i]
                    same[i] += x
                    while i <= N:
                        bit[i] += x
                        i += i & -i
        else:
            s = 0
            i = r - 1
            while i:
                s += bit[i]
                i &= i - 1
            i = l - 1
            while i:
                s -= bit[i]
                i &= i - 1
            out.append("Yes" if s == 0 else "No")
    print("\n".join(out))


main()
```

計算量：O(N + Q log N)

## 間違えやすいところ

- 端が文字列の外（0 や N）になるときは、何もしません。

## 覚えておきたいこと

「範囲を反転する」操作は、**隣との差**で見ると、2か所だけの変更になる。
