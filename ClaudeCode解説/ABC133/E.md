# ABC133 E - Virus Tree 2

[問題ページ](https://atcoder.jp/contests/abc133/tasks/abc133_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：根から順に塗る**

## 問題の要約

木の頂点を K 色で塗ります。距離が2以下の頂点は全部違う色にします。塗り方は何通りですか。10^9+7 で割った余りを求めてください。

- N, K ≤ 10^5

## 考え方

頂点1を根として、上から順に色を決めます。

- 根：K 通り
- 根の子：根と、先に塗った兄弟の色が使えない → `K−1, K−2, ...` 通り
- それ以外の頂点 v の子：v 自身、v の親、先に塗った兄弟の色が使えない → `K−2, K−3, ...` 通り

兄弟同士は距離2、子と「親の親」も距離2だからです。

使えない色どうしは全部違う色（お互いに距離2以下）なので、必ずこの数になります。

全部掛ければ答えです。使える色が 0 以下になったら、答えは 0 です。

## 小さい例で確認

入力
```text
3 3
1 2
2 3
```

出力
```text
6
```

1 が3通り、2 が2通り、3 が1通りで 6 通りです。

## コード

```python
import sys
input = sys.stdin.readline

N, K = map(int, input().split())
degree = [0] * (N + 1)
for _ in range(N - 1):
    a, b = map(int, input().split())
    degree[a] += 1
    degree[b] += 1

MOD = 10**9 + 7
ans = K
for v in range(1, N + 1):
    if v == 1:
        children = degree[v]
        choices = K - 1
    else:
        children = degree[v] - 1  # 親を除く
        choices = K - 2
    for i in range(children):
        ans = ans * max(0, choices - i) % MOD
print(ans)
```

計算量：O(N)

## 間違えやすいところ

- `max(0, ...)` がないと、マイナス同士の掛け算で変な値になることがあります。

## 覚えておきたいこと

木の塗り分けは、**根から順に「使えない色の数」**を数える。
