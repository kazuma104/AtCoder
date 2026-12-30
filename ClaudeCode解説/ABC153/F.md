# ABC153 F - Silver Fox vs Monster

[問題ページ](https://atcoder.jp/contests/abc153/tasks/abc153_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：左から順に倒す**

## 問題の要約

モンスターが数直線上にいます。爆弾を座標 x で使うと、`x−D` から `x+D` の範囲の全員の体力が A 減ります。全員を倒す最小の爆弾の数を求めてください。

- N ≤ 2×10^5

## 考え方

**一番左のモンスター**を考えます。これを倒す爆弾は、できるだけ右に置いた方が、ほかのモンスターにも当たって得です。だから、一番左のモンスターが範囲の左端になるように置きます。範囲は `X 〜 X + 2D` です。

左から順に、まだ倒れていないモンスターについて、必要な数の爆弾を使います。

爆弾の効果は、キュー（先に入れたものを先に出す列）で管理します。「効果の終わる位置」と「ダメージ」を入れておき、範囲を過ぎたものは取り出して引きます。

## 小さい例で確認

入力
```text
3 3 2
1 2
5 4
9 2
```

出力
```text
2
```

1 から 7 の範囲に1回。5 の残りは 2 で、5 から 11 に1回。9 も倒れます。

## コード

```python
import sys
from collections import deque
input = sys.stdin.readline

N, D, A = map(int, input().split())
monsters = sorted(tuple(map(int, input().split())) for _ in range(N))

queue = deque()  # (効果の終わる位置, ダメージ)
damage = 0  # 今の位置に効いているダメージ
total = 0
for x, h in monsters:
    while queue and queue[0][0] < x:  # 届かなくなった爆弾
        damage -= queue.popleft()[1]
    if h > damage:
        count = (h - damage + A - 1) // A  # 切り上げ
        total += count
        damage += count * A
        queue.append((x + 2 * D, count * A))
print(total)
```

計算量：O(N log N)

## 間違えやすいところ

- 爆弾の範囲は D ではなく、右に 2D まで届きます。

## 覚えておきたいこと

端のものから決めると、**置く場所が1つに決まる**。
