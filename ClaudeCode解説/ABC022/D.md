# ABC022 D - Big Bang

[問題ページ](https://atcoder.jp/contests/abc022/tasks/abc022_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：重心を使う**

## 問題の要約

N 個の星が、1回目の観測から「平行移動 → 回転 → P 倍に拡大」されて、2回目の位置になりました。どの星がどれに対応するかは分かりません。P を求めてください。

- N ≤ 10^5

## 考え方

### 対応が分からなくても比べられる量を探す

星の対応が分からないので、**全部の星から決まる量**で比べます。そこで**重心**（全部の点の平均の位置）を使います。

平行移動・回転・拡大をすると、重心も同じように動きます。だから、**重心から各星までの距離**は次のように変わります。

- 平行移動、回転 → 変わらない
- P 倍の拡大 → P 倍になる

### 比を取る

重心から一番遠い星までの距離も、ちょうど P 倍になります。

```
P = (2回目の、重心から一番遠い距離) ÷ (1回目の、重心から一番遠い距離)
```

## 小さい例で確認

入力
```text
2
0 0
2 0
5 5
5 9
```

出力
```text
2.0
```

1回目の重心は (1, 0) で、一番遠い距離は 1 です。2回目の重心は (5, 7) で、距離は 2 です。2 ÷ 1 = 2 倍です。

## コード

```python
import sys
from math import hypot
input = sys.stdin.readline


def farthest(points):
    # 重心から一番遠い点までの距離
    n = len(points)
    gx = sum(x for x, y in points) / n
    gy = sum(y for x, y in points) / n
    return max(hypot(x - gx, y - gy) for x, y in points)


N = int(input())
A = [tuple(map(int, input().split())) for _ in range(N)]
B = [tuple(map(int, input().split())) for _ in range(N)]
print(farthest(B) / farthest(A))
```

計算量：O(N)

## 間違えやすいところ

- 原点からの距離は、平行移動で変わってしまうので使えません。
- 「一番離れた2点」を探す方法でも解けますが、全部の組を調べると N² になります。

## 覚えておきたいこと

対応が分からないときは、**操作しても変わり方が分かる量**（重心など）を使う。
