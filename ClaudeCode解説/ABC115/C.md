# ABC115 C - Christmas Eve

[問題ページ](https://atcoder.jp/contests/abc115/tasks/abc115_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：並べ替え**

## 問題の要約

N 本の木から K 本を選び、「一番高い木と一番低い木の差」をできるだけ小さくしてください。

- N ≤ 10^5

## 考え方

高さの順に並べます。一番低い木を決めたら、残りはそこから**連続する K−1 本**を選ぶのが最善です。

連続する K 本の選び方を全部調べて、両端の差の最小を取ります。

## 小さい例で確認

入力
```text
5 3
12
5
9
20
10
```

出力
```text
3
```

並べると 5, 9, 10, 12, 20。9, 10, 12 で差は 3 です。

## コード

```python
import sys
input = sys.stdin.readline

N, K = map(int, input().split())
h = sorted(int(input()) for _ in range(N))
print(min(h[i + K - 1] - h[i] for i in range(N - K + 1)))
```

計算量：O(N log N)

## 間違えやすいところ

- 範囲は `N − K + 1` 個です。1つ少なくしないように注意します。

## 覚えておきたいこと

最大と最小の差は、**並べて連続する K 個**を見る。
