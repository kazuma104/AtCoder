# ABC183 F - Confluence

[問題ページ](https://atcoder.jp/contests/abc183/tasks/abc183_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：小さい方を大きい方へ**

## 問題の要約

N 人がクラスに分かれています。「a と b の集団を合わせる」「x の集団の中の、クラス y の人数を答える」という質問に順に答えてください。

- N, Q ≤ 2×10^5

## 考え方

集団は Union-Find で管理します。さらに、集団ごとに「クラス → 人数」の**辞書**を持ちます。

集団を合わせるときは、**小さい方の辞書の中身を、大きい方に**移します。

1人について考えると、移されるたびに、自分のいる集団の大きさは2倍以上になります。だから、1人が移される回数は最大でも約17回です。全体でも O(N log N) 回で済みます。

## 小さい例で確認

入力
```text
3 3
1 2 1
2 1 1
1 1 3
2 3 1
```

出力
```text
1
2
```

1 と 3 が合流して、クラス1が2人になります。

## コード

```python
import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
C = list(map(int, input().split()))
parent = list(range(N))
count = [{c: 1} for c in C]  # 集団ごとの、クラス → 人数


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


for _ in range(Q):
    t, a, b = map(int, input().split())
    if t == 1:
        a, b = find(a - 1), find(b - 1)
        if a == b:
            continue
        if len(count[a]) < len(count[b]):
            a, b = b, a
        for c, n in count[b].items():  # 小さい方を大きい方へ
            count[a][c] = count[a].get(c, 0) + n
        count[b] = None
        parent[b] = a
    else:
        print(count[find(a - 1)].get(b, 0))
```

計算量：O(N log² N) 以下

## 間違えやすいところ

- いつも b を a に移すと、大きい方を何度も移すことになり遅くなります。

## 覚えておきたいこと

データを合わせるときは、**小さい方を大きい方に**移す。
