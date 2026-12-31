# ABC213 D - Takahashi Tour

[問題ページ](https://atcoder.jp/contests/abc213/tasks/abc213_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：番号の小さい順のDFS**

## 問題の要約

木の都市 1 から出発します。まだ訪れていない隣の都市のうち番号が最小の所へ進み、なければ来た道を戻ります。訪れる順番を答えてください。

- N ≤ 2×10^5

## 考え方

これは、**深さ優先探索（DFS）**の動きそのものです。

隣の都市を番号の小さい順に並べておき、順に進みます。戻ってきたときにも、その都市を記録します。

再帰で書くと、深さが20万になって止まることがあるので、スタックを使います。「戻ってきた」ことは、子を積む前に、その子の下に親の番号を積んでおくことで表します。

## 小さい例で確認

入力
```text
4
1 2
4 2
3 1
```

出力
```text
1 2 4 2 1 3 1
```

2, 4 と進んで戻り、次に 3 へ行きます。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

path = []
seen = [False] * (N + 1)
stack = [1]
while stack:
    v = stack.pop()
    path.append(v)
    if seen[v]:  # 戻ってきただけ
        continue
    seen[v] = True
    # 大きい順に積むと、小さい順に取り出される
    for to in sorted(graph[v], reverse=True):
        if not seen[to]:
            stack.append(v)  # to から戻ってくる場所
            stack.append(to)
print(*path)
```

計算量：O(N log N)

## 間違えやすいところ

- スタックは後に入れたものから取り出すので、大きい番号から積みます。

## 覚えておきたいこと

再帰が深くなる DFS は、**スタックで書く**。戻りの記録も積んでおく。
