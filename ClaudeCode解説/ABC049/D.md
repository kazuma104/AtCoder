# ABC049 D - 連結

[問題ページ](https://atcoder.jp/contests/abc049/tasks/arc065_b) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：Union-Find を2つ**

## 問題の要約

N 個の都市が、道路と鉄道で結ばれています。各都市について、**道路でも鉄道でも**行ける都市の数（自分を含む）を求めてください。

- N ≤ 2×10^5

## 考え方

Union-Find を、道路用と鉄道用に2つ作ります。

都市 i について、「道路のグループの代表」と「鉄道のグループの代表」を調べて、組にします。

```
(道路の代表, 鉄道の代表)
```

2つの都市が道路でも鉄道でもつながっているのは、**この組が同じ**ときです。だから、同じ組を持つ都市の数を数えれば答えです。

## 小さい例で確認

入力
```text
4 2 1
1 2
2 3
2 3
```

出力
```text
1 2 2 1
```

道路では {1,2,3} と {4}、鉄道では {1}, {2,3}, {4} に分かれます。両方で同じなのは 2 と 3 です。

## コード

```python
import sys
from collections import Counter
input = sys.stdin.readline


def groups(N, count):
    # count 本の辺を読み、各都市の代表のリストを返す
    parent = list(range(N))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for _ in range(count):
        a, b = map(int, input().split())
        a, b = find(a - 1), find(b - 1)
        if a != b:
            parent[max(a, b)] = min(a, b)
    return [find(i) for i in range(N)]


N, K, L = map(int, input().split())
road = groups(N, K)
rail = groups(N, L)

pairs = list(zip(road, rail))
number = Counter(pairs)
print(*[number[p] for p in pairs])
```

計算量：O((N + K + L) log N)

## 間違えやすいところ

- 道路と鉄道を1つの Union-Find に入れると、乗り継いで行ける都市まで含めてしまいます。
- 代表は、全部つなぎ終わった後で `find` を使って求め直します。

## 覚えておきたいこと

「両方で同じグループ」は、**代表の組**が同じかどうかで判定する。
