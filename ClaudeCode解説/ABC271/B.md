# ABC271 B - Maintain Multiple Sequences

[問題ページ](https://atcoder.jp/contests/abc271/tasks/abc271_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：数列のリスト**

## 問題の要約

N 個の数列があります。Q 回、「s 番目の数列の t 番目の数」を答えてください。

- 長さの合計、Q は 2 × 10^5 以下

## 考え方

数列ごとにリストにして、それを並べたリストを作ります。`a[s][t]` ですぐに取り出せます。

入力の行の先頭は長さ L なので、そのまま残しておくと、t 番目がちょうど `[t]` になります。

## 小さい例で確認

入力
```text
2 2
3 1 4 7
2 5 9
1 3
2 1
```

出力
```text
7
5
```

1 番目の 3 番目は 7 です。

## コード

```python
import sys

input = sys.stdin.readline
N, Q = map(int, input().split())
a = [input().split() for _ in range(N)]
for _ in range(Q):
    s, t = map(int, input().split())
    print(a[s - 1][t])
```

計算量：O(長さの合計 + Q)

## 間違えやすいところ

- 全部を同じ長さの表にすると、大きすぎて入りません。

## 覚えておきたいこと

長さの違う列は、**リストのリスト**。
