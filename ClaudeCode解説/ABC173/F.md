# ABC173 F - Intervals on Tree

[問題ページ](https://atcoder.jp/contests/abc173/tasks/abc173_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：木は「頂点 − 辺」**

## 問題の要約

木の頂点のうち、番号が L 以上 R 以下のものだけを残したときの、つながったかたまりの数を f(L,R) とします。全部の (L, R) についての合計を求めてください。

- N ≤ 2×10^5

## 考え方

木から頂点をいくつか残した形には輪がないので、

```
かたまりの数 = 頂点の数 − 辺の数
```

です。だから、頂点と辺が、それぞれ**何個の (L, R) で残るか**を数えます。

- 頂点 i が残る：L ≤ i ≤ R なので `i × (N − i + 1)` 通り
- 辺 (u, v)（u < v）が残る：L ≤ u、v ≤ R なので `u × (N − v + 1)` 通り

## 小さい例で確認

入力
```text
3
1 3
2 3
```

出力
```text
7
```

頂点は 3+4+3 = 10、辺は 1×1 + 2×1 = 3 で、10 − 3 = 7 です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
ans = sum(i * (N - i + 1) for i in range(1, N + 1))
for _ in range(N - 1):
    u, v = sorted(map(int, input().split()))
    ans -= u * (N - v + 1)
print(ans)
```

計算量：O(N)

## 間違えやすいところ

- u と v のどちらが小さいかは決まっていません。

## 覚えておきたいこと

輪のないグラフでは、**かたまりの数 = 頂点 − 辺**。
