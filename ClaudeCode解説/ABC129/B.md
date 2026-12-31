# ABC129 B - Balance

[問題ページ](https://atcoder.jp/contests/abc129/tasks/abc129_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：境目を全部試す**

## 問題の要約

N 個の重りを、番号の境目で前と後ろの 2 グループに分けます。重さの合計の差の最小を求めてください。

- N ≤ 100

## 考え方

前のグループの合計を s、全体を `total` とすると、後ろは `total − s`、差は `|total − 2s|` です。

境目を 1 つずつ進めながら s に足していき、差の最小を取ります。

## 小さい例で確認

入力
```text
3
1 2 3
```

出力
```text
0
```

1 + 2 と 3 に分けます。

## コード

```python
N = int(input())
W = list(map(int, input().split()))
total = sum(W)
best = total
s = 0
for w in W[:-1]:
    s += w
    best = min(best, abs(total - 2 * s))
print(best)
```

計算量：O(N)

## 間違えやすいところ

- 重りの順番は変えられません。番号の境目だけです。

## 覚えておきたいこと

前の合計が分かれば、**後ろは引き算**で分かる。
