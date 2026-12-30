# ABC479 C - Bento Packing

[問題ページ](https://atcoder.jp/contests/abc479/tasks/abc479_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：20 個なので、全部の選び方を試す**

## 問題の要約

N 個のおかず（おいしさ A_i、体積 B_i）から、体積の合計が W 以下になるように選びます。おいしさの合計の最大を求めてください。

- N ≤ 20、W ≤ 10^9

## 考え方

W が大きいので、体積ごとの DP はできません。しかし、N が 20 以下なので、選び方は `2^20` ≒ 100 万通りです。**全部試せます**。

おかずを1つずつ加えながら、「今までの選び方全部の（体積、おいしさ）」のリストを作ります。加える前のリストに、新しいおかずを足したものを、つなげるだけです。

numpy なら、つなげる計算もまとめてできます。

## 小さい例で確認

入力
```text
3 5
4 3
3 2
5 4
```

出力
```text
7
```

1つ目と 2つ目で、体積 5、おいしさ 7 です。

## コード

```python
import numpy as np

N, W = map(int, input().split())
taste = np.zeros(1, dtype=np.int64)
size = np.zeros(1, dtype=np.int64)
for _ in range(N):
    a, b = map(int, input().split())
    taste = np.concatenate((taste, taste + a))
    size = np.concatenate((size, size + b))
print(taste[size <= W].max())
```

計算量：O(2^N)

## 間違えやすいところ

- 1つも選ばない場合（0）もあります。

## 覚えておきたいこと

N が 20 以下なら、**2^N 通りを全部試す**。
