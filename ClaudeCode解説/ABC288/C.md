# ABC288 C - Don’t be cycle

[問題ページ](https://atcoder.jp/contests/abc288/tasks/abc288_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：つないでも、つながりが増えない辺**

## 問題の要約

グラフから辺を何本か消して、輪（閉路）がないようにします。消す辺の最小の本数を求めてください。

- N, M ≤ 2×10^5

## 考え方

辺を1本ずつ足していくと考えます。

- 両端がまだつながっていない辺：足しても輪はできない → 残す
- 両端が**すでにつながっている**辺：足すと輪ができる → 消す

「すでにつながっているか」は、**UnionFind** ですぐに分かります。消す辺を数えれば答えです。

どの順番で足しても、残せる本数は同じ（`N − 連結成分の個数`）なので、これが最小です。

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
1
```

3 と 1 は、すでにつながっています。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
parent = list(range(N + 1))


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


ans = 0
for _ in range(M):
    a, b = map(int, input().split())
    a, b = find(a), find(b)
    if a == b:
        ans += 1
    else:
        parent[a] = b
print(ans)
```

計算量：O(N + M log N)

## 間違えやすいところ

- 輪がいくつあるかを直接数えるのは大変です。

## 覚えておきたいこと

輪ができるのは、**すでにつながっている2つ**をつないだとき。
