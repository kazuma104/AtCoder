# ABC206 D - KAIBUNsyo

[問題ページ](https://atcoder.jp/contests/abc206/tasks/abc206_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じにする数をつなぐ**

## 問題の要約

「値 x を全部 y に置き換える」操作で、数列を回文にします。最小の操作の回数を求めてください。

- N ≤ 2×10^5

## 考え方

回文にするには、`A_i` と `A_{N+1−i}` を同じ値にしなければいけません。

値を頂点として、同じにしたい値同士を線でつなぎます。つながったかたまりは、全部同じ値にする必要があります。k 種類の値のかたまりは、**k−1 回**の操作で1つにできます。

**Union-Find** で2つの値をつなぎ、「まだつながっていなかった」回数を数えれば、それが答えです。

## 小さい例で確認

入力
```text
4
1 2 3 1
```

出力
```text
1
```

2 と 3 を同じにするので1回です。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
parent = list(range(2 * 10**5 + 1))


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


count = 0
for i in range(N // 2):
    a, b = find(A[i]), find(A[N - 1 - i])
    if a != b:
        parent[a] = b
        count += 1
print(count)
```

計算量：ほぼ O(N)

## 間違えやすいところ

- 違う組の数をそのまま数えると、同じ置き換えを何度も数えてしまいます。

## 覚えておきたいこと

「同じにする」条件は、**Union-Find でつなぐ**。
