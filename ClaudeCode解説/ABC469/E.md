# ABC469 E - Pro Exam Eligibility

[問題ページ](https://atcoder.jp/contests/abc469/tasks/abc469_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：勝率を決めて、式を分ける**

## 問題の要約

o（勝ち）と x（負け）の文字列 S があります。o が K 個以上ある続いた範囲の、勝率（o の個数 ÷ 長さ）の最大を求めてください。

- N ≤ 10^6

## 考え方

「勝率を x 以上にできるか」を考えて、**二分探索**します。

### 式を直す

範囲のはしは、o だけを考えればよいです（はしの x を取り除くと、勝率が上がる）。o の場所を `p_0, p_1, …` とします。i 番目の o から j 番目の o までの勝率が x 以上とは、

```
j − i + 1 ≥ x (p_j − p_i + 1)
⇔ (j + 1 − x (p_j + 1)) − (i − x p_i) ≥ 0
```

j の部分と i の部分に分かれました。j を決めると、`i ≤ j − K + 1` の中で、`i − x p_i` の**最小**を使えばよいです。左からの最小を計算しておけば、O(N) で判定できます。

numpy でまとめて計算し、40 回ほどくり返します。

## 小さい例で確認

入力
```text
6 2
oxxoxo
```

出力
```text
0.6666666666
```

4〜6 文字目で 2/3 です。

## コード

```python
import numpy as np

N, K = map(int, input().split())
S = np.frombuffer(input().encode(), dtype=np.uint8)
p = np.flatnonzero(S == ord("o")).astype(np.float64)
m = len(p)
number = np.arange(m, dtype=np.float64)
low, high = 0.0, 1.0
for _ in range(35):
    x = (low + high) / 2
    left = np.minimum.accumulate((number - x * p)[:m - K + 1])
    right = (number + 1 - x * (p + 1))[K - 1:]
    if (right - left).max() >= 0:
        low = x
    else:
        high = x
print(high)
```

計算量：O(N × くり返しの回数)

## 間違えやすいところ

- 「ちょうど K 個」が最善とは限りません。もっと長い方がよいことがあります。

## 覚えておきたいこと

割合の最大は、**割合を決めて二分探索**。式を「右はし」と「左はし」に分ける。
