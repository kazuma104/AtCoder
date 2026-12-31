# ABC145 C - Average Length

[問題ページ](https://atcoder.jp/contests/abc145/tasks/abc145_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：平均は「ペアごと」に考える**

## 問題の要約

N 個の町を全部1回ずつ訪れる順番は N! 通りあります。移動距離の平均を求めてください。

- N ≤ 8

## 考え方

全部の順番（最大 40320 通り）を試しても解けますが、もっと簡単に考えられます。

2つの町のペアが、**隣り合って訪れられる割合**を考えます。N 個の並びには隣同士の場所が N−1 か所あり、ペアは全部で `N(N−1)÷2` 個なので、どのペアも `(N−1) ÷ (N(N−1)÷2) = 2/N` の割合で隣り合います。

だから、答えは `全部のペアの距離の合計 × 2 ÷ N` です。

## 小さい例で確認

入力
```text
2
0 0
3 4
```

出力
```text
5.0
```

どちらの順番でも距離 5 です。

## コード

```python
from math import hypot

N = int(input())
towns = [tuple(map(int, input().split())) for _ in range(N)]
total = 0
for i in range(N):
    for j in range(i):
        x1, y1 = towns[i]
        x2, y2 = towns[j]
        total += hypot(x1 - x2, y1 - y2)
print(total * 2 / N)
```

計算量：O(N²)

## 間違えやすいところ

- 同じペアを2回数えないようにします。

## 覚えておきたいこと

平均は、**それぞれのペアが何割の確率で出てくるか**で計算できる。
