# ABC235 C - The Kth Time Query

[問題ページ](https://atcoder.jp/contests/abc235/tasks/abc235_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：値ごとに場所のリストを作る**

## 問題の要約

数列 A を前から見たとき、数 x が k 回目に出てくるのは何番目ですか（なければ −1）。質問は Q 個です。

- N, Q ≤ 2×10^5

## 考え方

先に、数ごとに「出てくる場所」を順に並べたリストを作っておきます。辞書を使えば、`places[x]` でリストを取り出せます。

k 回目の場所は、リストの k 番目です。リストの長さが k より短ければ −1 です。

## 小さい例で確認

入力
```text
4 2
1 1 2 1
1 3
2 2
```

出力
```text
4
-1
```

1 が出てくるのは 1, 2, 4 番目です。

## コード

```python
import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
A = list(map(int, input().split()))
places = {}
for i, a in enumerate(A, 1):
    places.setdefault(a, []).append(i)
for _ in range(Q):
    x, k = map(int, input().split())
    p = places.get(x, [])
    print(p[k - 1] if len(p) >= k else -1)
```

計算量：O(N + Q)

## 間違えやすいところ

- 質問のたびに A を最初から見ると、最大で400億回になります。

## 覚えておきたいこと

「○回目の場所」は、先に**値ごとの場所のリスト**を作っておく。
