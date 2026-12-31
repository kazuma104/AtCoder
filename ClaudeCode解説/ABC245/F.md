# ABC245 F - Endless Walk

[問題ページ](https://atcoder.jp/contests/abc245/tasks/abc245_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行き止まりを順に取り除く**

## 問題の要約

有向グラフで、いくらでも移動を続けられる頂点は何個ありますか。

- N, M ≤ 2×10^5

## 考え方

移動を続けられない頂点とは、どう進んでも**行き止まり**に着く頂点です。

そこで、行き止まりから順に取り除いていきます。

1. 出ていく辺が 0 本の頂点を取り除く
2. 取り除いた頂点へ向かう辺を消す。それで出ていく辺が 0 本になった頂点も取り除く
3. 繰り返す

残った頂点は、必ず「残った頂点への辺」を持つので、いつまでも動けます。

## 小さい例で確認

入力
```text
4 4
1 2
2 3
3 1
3 4
```

出力
```text
3
```

4 は行き止まりです。1, 2, 3 は輪になっています。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
back = [[] for _ in range(N + 1)]  # 逆向きの辺
out = [0] * (N + 1)  # 出ていく辺の数
for _ in range(M):
    u, v = map(int, input().split())
    back[v].append(u)
    out[u] += 1
removed = [v for v in range(1, N + 1) if out[v] == 0]
for v in removed:
    for u in back[v]:
        out[u] -= 1
        if out[u] == 0:
            removed.append(u)
print(N - len(removed))
```

計算量：O(N + M)

## 間違えやすいところ

- 輪の上の頂点だけでなく、輪へ行ける頂点も答えに入ります。

## 覚えておきたいこと

「いつか止まる」頂点は、**行き止まりから逆向きに**取り除く（トポロジカルソート）。
