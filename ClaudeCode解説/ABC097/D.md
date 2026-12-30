# ABC097 D - Equals

[問題ページ](https://atcoder.jp/contests/abc097/tasks/arc097_b) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：Union-Find**

## 問題の要約

順列 p と、入れ替えてよい位置のペアが M 個あります。何度でも入れ替えられるとき、`p_i = i` となる i の個数を最大にしてください。

- N, M ≤ 10^5

## 考え方

入れ替えられる位置を線で結ぶと、**つながっている位置同士**では、中の数を自由に並べ替えられます。

だから、位置 i に数 i を持ってこられるのは、「数 i が今ある位置」と「位置 i」がつながっているときです。

今、位置 i には数 p_i があります。だから、「位置 i と、位置 p_i が同じグループ」である i の個数を数えれば答えです。

## 小さい例で確認

入力
```text
4 2
2 1 4 3
1 2
2 3
```

出力
```text
2
```

1, 2, 3 がつながっています。数 1 と 2 は正しい位置に戻せますが、3 と 4 は位置4がつながっていないので戻せません。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
p = [int(x) - 1 for x in input().split()]
parent = list(range(N))


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


for _ in range(M):
    x, y = map(int, input().split())
    a, b = find(x - 1), find(y - 1)
    if a != b:
        parent[a] = b

print(sum(1 for i in range(N) if find(i) == find(p[i])))
```

計算量：O((N + M) log N)

## 間違えやすいところ

- 直接入れ替えられなくても、途中の位置を経由すれば移動できます。

## 覚えておきたいこと

「何度でも入れ替えられる」は、**つながった範囲で自由に並べ替えられる**。
