# ABC277 C - Ladder Takahashi

[問題ページ](https://atcoder.jp/contests/abc277/tasks/abc277_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：はしごをたどって行ける階を全部調べる**

## 問題の要約

10^9 階建てのビルに N 本のはしごがあり、はしご i は A_i 階と B_i 階をつないでいます（どちらの向きにも使える）。1階から出発して、行ける一番高い階を答えてください。

- N ≤ 2×10^5

## 考え方

階を頂点、はしごを辺と考えると、「頂点1から行ける頂点の中の最大値」を求める問題です。これは**幅優先探索（BFS）**でできます。

階は 10^9 までありますが、はしごが出ている階は多くても `2N` 個です。だから、長さ 10^9 のリストではなく、**辞書**でグラフを作ります。

1階にはしごがなければ、答えは 1 です。

## 小さい例で確認

入力
```text
3
1 4
4 8
5 9
```

出力
```text
8
```

1 → 4 → 8 と上れます。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
graph = {}
for _ in range(N):
    a, b = map(int, input().split())
    graph.setdefault(a, []).append(b)
    graph.setdefault(b, []).append(a)
seen = {1}
queue = [1]
for v in queue:
    for u in graph.get(v, []):
        if u not in seen:
            seen.add(u)
            queue.append(u)
print(max(seen))
```

計算量：O(N)

## 間違えやすいところ

- 高い階に行くために、いったん低い階へ下りることもあります。

## 覚えておきたいこと

頂点の番号がとても大きいグラフは、**辞書**で作る。
