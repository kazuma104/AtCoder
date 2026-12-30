# ABC150 C - Count Order

[問題ページ](https://atcoder.jp/contests/abc150/tasks/abc150_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：順列を全部並べる**

## 問題の要約

1〜N の順列 P と Q が、辞書順でそれぞれ何番目かを調べ、差の絶対値を求めてください。

- N ≤ 8

## 考え方

順列は最大でも `8! = 40320` 個なので、全部作って何番目かを調べます。

`itertools.permutations` に小さい順の列を渡すと、**辞書順**に作ってくれます。`index` で場所を探し、差をとれば答えです。

## 小さい例で確認

入力
```text
3
1 3 2
3 1 2
```

出力
```text
3
```

辞書順で2番目と5番目です。

## コード

```python
from itertools import permutations

N = int(input())
P = tuple(map(int, input().split()))
Q = tuple(map(int, input().split()))
all_orders = list(permutations(range(1, N + 1)))
print(abs(all_orders.index(P) - all_orders.index(Q)))
```

計算量：O(N! × N)

## 間違えやすいところ

- `permutations` が作るのはタプルなので、P と Q もタプルにします。

## 覚えておきたいこと

**N ≤ 8 の並び順**は全部試せる。
