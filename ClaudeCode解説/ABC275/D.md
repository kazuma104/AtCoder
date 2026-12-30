# ABC275 D - Yet Another Recursive Function

[問題ページ](https://atcoder.jp/contests/abc275/tasks/abc275_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じ値を2回計算しない**

## 問題の要約

`f(0) = 1`、`f(k) = f(k÷2) + f(k÷3)`（切り捨て）で決まる関数の、f(N) を求めてください。

- N ≤ 10^18

## 考え方

そのまま再帰すると、同じ値を何度も計算してしまい、とても遅くなります。

出てくる数を考えると、「2で a 回、3で b 回割った数」なので、`N ÷ (2^a × 3^b)` の形しかありません。a は60以下、b は38以下なので、**全部で2000種類くらい**です。

だから、1回計算した値を辞書に入れておき、2回目からはそれを使えばよいです（**メモ化再帰**）。Python では、`functools.lru_cache` を付けるだけでできます。

## 小さい例で確認

入力
```text
2
```

出力
```text
3
```

f(1) = f(0) + f(0) = 2、f(2) = f(1) + f(0) = 3 です。

## コード

```python
from functools import lru_cache


@lru_cache(maxsize=None)
def f(k):
    if k == 0:
        return 1
    return f(k // 2) + f(k // 3)


print(f(int(input())))
```

計算量：O(log² N)

## 間違えやすいところ

- 長さ N の配列を作ることはできません。辞書（メモ）を使います。

## 覚えておきたいこと

再帰で出てくる値の**種類が少ない**なら、メモ化で一気に速くなる。
