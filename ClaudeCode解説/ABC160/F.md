# ABC160 F - Distributing Integers

[問題ページ](https://atcoder.jp/contests/abc160/tasks/abc160_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部の頂点を根にする（全方位木DP）**

## 問題の要約

木の頂点 k に 1 を書き、次に「書かれた頂点の隣」に 2, 3, ... と順に書いていきます。書き方の数を、全部の k について求めてください（10^9+7 で割った余り）。

- N ≤ 2×10^5

## 考え方

### k を根にしたときの公式

k を根とすると、「親は子より先」という順番の数です。これは有名な公式で、

```
N! ÷ (全部の頂点の部分木の大きさの積)
```

となります。「それぞれの部分木の中で、その根が一番先になる確率は `1 ÷ 部分木の大きさ`」と考えると分かります。

### 根を隣に移す

根を、親 p から子 c に移します。部分木の大きさが変わるのは、p と c だけです。

- c の大きさ：`size[c]` → N
- p の大きさ：N → `N − size[c]`

だから、

```
ans[c] = ans[p] × size[c] ÷ (N − size[c])
```

根を1に決めて一度計算すれば、残りは上から順に求まります。

## 小さい例で確認

入力
```text
3
1 2
1 3
```

出力
```text
2
1
1
```

1 から始めると、2 と 3 の順番が2通り。2 からは 2→1→3 の1通りです。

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

MOD = 10**9 + 7
inv = [0, 1]  # inv[i] = i の逆元
for i in range(2, N + 1):
    inv.append(MOD - (MOD // i) * inv[MOD % i] % MOD)

parent = [0] * (N + 1)
order = [1]
for v in order:  # 根から順に並べる
    for u in graph[v]:
        if u != parent[v]:
            parent[u] = v
            order.append(u)

size = [1] * (N + 1)
for v in reversed(order):
    size[parent[v]] += size[v]

ans = [1] * (N + 1)
for v in range(1, N + 1):  # N! ÷ (部分木の大きさの積)
    ans[1] = ans[1] * v % MOD * inv[size[v]] % MOD
for v in order[1:]:
    ans[v] = ans[parent[v]] * size[v] % MOD * inv[N - size[v]] % MOD
print("\n".join(map(str, ans[1:])))
```

計算量：O(N)

## 間違えやすいところ

- 頂点ごとに根を変えて全部計算し直すと、O(N²) になります。

## 覚えておきたいこと

「全部の頂点が根のとき」は、**隣に移したときの変化**だけを計算する。
