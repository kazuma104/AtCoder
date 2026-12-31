# ABC391 D - Gravity

[問題ページ](https://atcoder.jp/contests/abc391/tasks/abc391_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：列ごとの k 番目が、同時に消える**

## 問題の要約

W 列のマスに、N 個の 1×1 のブロックがあります。毎秒、「一番下の行が全部埋まっていれば消す」「残りのブロックは、下が空いていれば1つ落ちる」を行います。時刻 T + 0.5 にブロック A があるかどうかを、Q 回答えてください。

- N, Q ≤ 2×10^5

## 考え方

列の中の順番は変わりません。各列を下から数えて、1番目のブロックが全部そろったら消え、次に2番目が全部そろったら消え、…となります。だから、**k 番目のブロックたちは、同時に消えます**。

k 番目がそろうのはいつでしょうか。高さ Y のブロックは、じゃまがなければ、時刻 Y − 1 に一番下に着きます。一番遅いものに合わせるので、`max(k 番目の Y) − 1` にそろい、次の時刻 `max(k 番目の Y)` に消えます。前の行（k − 1 番目）は、それより早く消えているので、じゃまになりません。

k 番目のブロックがない列が1つでもあれば、k 番目は永遠に消えません。

質問は、「消える時刻 > T なら `Yes`」です。

## 小さい例で確認

入力
```text
5 3
1 1
1 2
2 2
3 2
2 3
6
1 1
1 2
2 3
2 5
3 4
3 5
```

出力
```text
Yes
Yes
No
Yes
No
Yes
```

1番目のブロック（1, 3, 4）は、時刻 2 に消えます。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, W = data[0], data[1]
    X, Y = data[2:2 + 2 * N:2], data[3:2 + 2 * N:2]
    INF = 1 << 60
    height = [0] * (W + 1)  # 列ごとの、今までに見たブロックの数
    order = [0] * N  # 列の下から何番目か
    vanish = [0] * N  # k 番目が消える時刻
    count = [0] * N  # k 番目のブロックの個数
    for i in sorted(range(N), key=Y.__getitem__):
        k = height[X[i]]
        height[X[i]] += 1
        order[i] = k
        vanish[k] = Y[i]  # Y の小さい順なので、最後に入るのが最大
        count[k] += 1
    for k in range(N):
        if count[k] < W:
            vanish[k] = INF
    q = 2 + 2 * N
    out = []
    for i in range(q + 1, q + 1 + 2 * data[q], 2):
        t, a = data[i], data[i + 1] - 1
        out.append("Yes" if vanish[order[a]] > t else "No")
    print("\n".join(out))


main()
```

計算量：O(N log N + Q)

## 間違えやすいところ

- 時刻を1つずつ進めると、10^9 回になります。

## 覚えておきたいこと

落ちて消える問題は、**列ごとの順番が変わらない**ことに注目する。
