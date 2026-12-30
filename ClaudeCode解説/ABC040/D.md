# ABC040 D - 道路の老朽化対策について

[問題ページ](https://atcoder.jp/contests/abc040/tasks/abc040_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：Union-Find + 質問の並べ替え**

## 問題の要約

N 個の都市と、造られた年つきの道路が M 本あります。各国民は、w 年以前に造られた道路を使いません。都市 v から行ける都市の数（v 自身を含む）を、Q 人それぞれについて求めてください。

- N, Q ≤ 10^5、M ≤ 2×10^5

## 考え方

### 道路を足すのは簡単、減らすのは難しい

都市のつながりは **Union-Find** で管理できますが、できるのは「つなぐ」ことだけで、切ることはできません。

### 質問の順番を変える

答えは後でまとめて出力できるので、質問を**都合のよい順番**で処理します。

w の**大きい順**に処理すると、使える道路（w より新しい）は増える一方です。

1. 質問を w の大きい順、道路を年の新しい順に並べる
2. 質問ごとに、w より新しい道路を全部つなぐ
3. v のグループの大きさを答えとして記録する

最後に、元の順番で出力します。

## 小さい例で確認

入力
```text
3 2
1 2 2000
2 3 1990
2
1 1995
1 1980
```

出力
```text
2
3
```

1995年以前の道路を使わない人は、1-2 だけ使えるので2都市です。1980年以前を使わない人は、両方使えるので3都市です。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
roads = []
for _ in range(M):
    a, b, y = map(int, input().split())
    roads.append((y, a, b))
roads.sort()  # 新しい道路を後ろから取り出す

Q = int(input())
questions = []
for i in range(Q):
    v, w = map(int, input().split())
    questions.append((w, v, i))
questions.sort(reverse=True)

parent = list(range(N + 1))
size = [1] * (N + 1)


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


ans = [0] * Q
for w, v, i in questions:
    while roads and roads[-1][0] > w:
        _, a, b = roads.pop()
        a, b = find(a), find(b)
        if a != b:
            if size[a] < size[b]:
                a, b = b, a
            parent[b] = a
            size[a] += size[b]
    ans[i] = size[find(v)]

print("\n".join(map(str, ans)))
```

計算量：O(M log M + Q log Q)

## 間違えやすいところ

- ちょうど w 年の道路は使いません。`>= w` ではなく `> w` です。
- 並べ替えた後も、元の順番で出力できるように、質問の番号を持っておきます。

## 覚えておきたいこと

質問は**好きな順番で答えてよい**（オフライン処理）。Union-Find では「増える順」に並べる。
