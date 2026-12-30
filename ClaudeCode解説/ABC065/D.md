# ABC065 D - Built?

[問題ページ](https://atcoder.jp/contests/abc065/tasks/arc076_b) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最小全域木（辺を減らす）**

## 問題の要約

N 個の街を道でつなぎます。2つの街の間に道を造る費用は、`min(x の差, y の差)` です。全部の街をつなぐ最小の費用を求めてください。

- N ≤ 10^5

## 考え方

### 最小全域木

全部をつなぐ最小の費用は、クラスカル法（安い辺から順に使う）で求まります。ただし、全部の組を考えると約50億本の辺になり、多すぎます。

### 隣だけで足りる

3つの街が、x の順に A, B, C と並んでいるとします。A と C を「x の差」で直接つなぐ費用は、A–B と B–C をつなぐ費用の合計以上です。だから、直接つなぐ必要はありません。

つまり、

- x 座標で並べたときの**隣同士**
- y 座標で並べたときの**隣同士**

だけを候補にすれば十分です。辺は約 2N 本に減り、クラスカル法が使えます。

## 小さい例で確認

入力
```text
3
0 0
5 1
9 7
```

出力
```text
5
```

街1と街2は min(5,1) = 1、街2と街3は min(4,6) = 4 で、合計 5 です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
points = [tuple(map(int, input().split())) for _ in range(N)]

# x の順、y の順で隣り合う街だけを候補にする
edges = []
for axis in (0, 1):
    order = sorted(range(N), key=lambda i: points[i][axis])
    for a, b in zip(order, order[1:]):
        edges.append((points[b][axis] - points[a][axis], a, b))
edges.sort()

parent = list(range(N))


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


total = 0
for cost, a, b in edges:
    a, b = find(a), find(b)
    if a != b:
        parent[a] = b
        total += cost
print(total)
```

計算量：O(N log N)

## 間違えやすいところ

- 辺の費用に min を取る必要はありません。x の辺と y の辺を両方入れておけば、安い方が先に使われます。

## 覚えておきたいこと

最小全域木で辺が多すぎるときは、**使う可能性のある辺だけ**に絞る。
