# ABC210 E - Ring MST

[問題ページ](https://atcoder.jp/contests/abc210/tasks/abc210_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最大公約数とクラスカル法**

## 問題の要約

0〜N−1 の頂点があります。操作 i は、C_i 円で「頂点 x と x + A_i（N で割った余り）」を結びます。全部をつなぐ最小の費用を求めてください（無理なら −1）。

- N ≤ 10^9、M ≤ 10^5

## 考え方

**安い操作から順に**、役に立つだけ使います（クラスカル法と同じ考え方）。

### つながりの数

操作 A_1, ..., A_k を好きなだけ使ったとき、つながる頂点は「差が、`N, A_1, ..., A_k` の**最大公約数 g** の倍数」のものです。だから、かたまりの数はちょうど **g 個**です。

最初は g = N（かたまりは N 個）です。

操作 i を加えると、かたまりの数は `g` から `gcd(g, A_i)` に減ります。1本の線でかたまりは1つ減るので、必要な線は `g − gcd(g, A_i)` 本です。

最後に g = 1 になれば、全部つながっています。

## 小さい例で確認

入力
```text
4 2
2 1
1 3
```

出力
```text
5
```

2 で 4 → 2 個（2本、2円）、1 で 2 → 1 個（1本、3円）で合計5円です。

## コード

```python
import sys
from math import gcd
input = sys.stdin.readline

N, M = map(int, input().split())
operations = []
for _ in range(M):
    a, c = map(int, input().split())
    operations.append((c, a))
operations.sort()

ans = 0
g = N  # かたまりの数
for c, a in operations:
    new = gcd(g, a)
    ans += (g - new) * c
    g = new
print(ans if g == 1 else -1)
```

計算量：O(M log M)

## 間違えやすいところ

- 頂点が10億個あるので、Union-Find は使えません。

## 覚えておきたいこと

円の上を一定の幅で進むつながりは、**最大公約数**で決まる。
