# ABC394 E - Palindromic Shortest Path

[問題ページ](https://atcoder.jp/contests/abc394/tasks/abc394_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：真ん中から、両側に同じ文字を足す**

## 問題の要約

N 頂点の有向グラフの辺に、英小文字が書いてあります。(i, j) の全部の組について、i から j への道で、文字をつなげると回文になるものの、最小の長さを求めてください（なければ −1）。

- N ≤ 100

## 考え方

回文は、真ん中から両側に、同じ文字を1つずつ足して作れます。そこで、(i, j) の組を頂点と考えて、**幅優先探索**をします。

- 長さ 0：(i, i)（空の文字列）
- 長さ 1：辺 i → j があるときの (i, j)
- (i, j) から：辺 p → i と j → q の文字が同じなら、(p, q) に、長さ + 2 で行ける

長さ 0 のものを全部、次に長さ 1 のものを全部キューに入れて始めれば、短い順に見つかります。

### 速くする

p と q の全部の組を調べると、`N^4` = 1億回になることがあります。p を決めたら、q は「j から文字 c で行ける頂点」のうち、「(p, q) がまだ見つかっていない」ものだけです。これを**ビット**の計算で一度に求めます。

## 小さい例で確認

入力
```text
4
ab--
--b-
---a
c---
```

出力
```text
0 1 2 4
-1 0 1 -1
3 -1 0 1
1 -1 -1 0
```

公式の例と同じです。

## コード

```python
def main():
    N = int(input())
    C = [input() for _ in range(N)]
    inside = [[] for _ in range(N)]  # inside[i] = (p, 文字)、辺 p → i
    after = [{} for _ in range(N)]  # after[j][文字] = 行ける頂点の集合（ビット）
    for i in range(N):
        for j in range(N):
            c = C[i][j]
            if c != "-":
                inside[j].append((i, c))
                after[i][c] = after[i].get(c, 0) | 1 << j
    dist = [[-1] * N for _ in range(N)]
    rest = [(1 << N) - 1] * N  # rest[p] = まだ見つかっていない q の集合
    queue = []
    for i in range(N):
        dist[i][i] = 0
        rest[i] ^= 1 << i
        queue.append((i, i))
    for i in range(N):
        for j in range(N):
            if i != j and C[i][j] != "-":
                dist[i][j] = 1
                rest[i] ^= 1 << j
                queue.append((i, j))
    for i, j in queue:
        d = dist[i][j] + 2
        out = after[j]
        for p, c in inside[i]:
            new = out.get(c, 0) & rest[p]
            if new:
                rest[p] ^= new
                while new:
                    low = new & -new
                    new ^= low
                    q = low.bit_length() - 1
                    dist[p][q] = d
                    queue.append((p, q))
    for row in dist:
        print(*row)


main()
```

計算量：O(N³)（ビットの計算を使った場合）

## 間違えやすいところ

- 自己ループ（i → i の辺）があっても、(i, i) の答えは 0 です。

## 覚えておきたいこと

回文の道は、**両はしの組を頂点にして、真ん中から外へ**広げる。
