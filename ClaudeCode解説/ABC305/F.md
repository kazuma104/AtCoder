# ABC305 F - Dungeon Explore

[問題ページ](https://atcoder.jp/contests/abc305/tasks/abc305_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：深さ優先で進んで、行き止まりならもどる**

## 問題の要約

（対話形式の問題）N 頂点のグラフの頂点 1 から始めます。今いる頂点の隣だけが分かります。2N 回以下の移動で頂点 N に着いてください。

- N ≤ 100

## 考え方

**深さ優先探索**をそのまま行います。

- まだ行ったことのない隣があれば、そこへ進む
- なければ、来た道を1つもどる

新しい頂点へ進むのは N − 1 回まで、もどるのも N − 1 回までなので、合わせて `2N − 2` 回以下です。グラフはつながっているので、必ず頂点 N に着きます。

来た道は、スタックに積んでおきます。

## 小さい例で確認

```text
（省略）
```

1 → 3 → 2 → 4 のように進み、行き止まりならもどります。

## コード

```python
N, M = map(int, input().split())
visited = [False] * (N + 1)
visited[1] = True
path = [1]  # 来た道
while True:
    answer = input().split()
    if answer[0] in ("OK", "-1"):
        break
    near = list(map(int, answer[1:]))
    new = [v for v in near if not visited[v]]
    if new:
        v = new[-1]
        visited[v] = True
        path.append(v)
    else:
        path.pop()
        v = path[-1]
    print(v, flush=True)
```

計算量：移動は 2N − 2 回以下

## 間違えやすいところ

- 出力のたびに `flush` をします。OK を受け取ったらすぐに終わります。

## 覚えておきたいこと

深さ優先探索で全部の頂点を回るのに必要な移動は、**2 × (N − 1) 回**。
