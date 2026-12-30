# ABC383 E - Sum of Max Matching

[問題ページ](https://atcoder.jp/contests/abc383/tasks/abc383_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：辺を軽い順につないで、そのたびに組を作る**

## 問題の要約

重み付きのつながったグラフがあります。`f(x, y)` = x から y への道で、通る辺の重みの最大を一番小さくした値、とします。数列 A と B（各 K 個）の組み合わせ方を自由に決めて、`f(A_i, B_i)` の合計を最小にしてください。

- N, M ≤ 2×10^5

## 考え方

辺を**軽い順**に加えていきます（クラスカル法）。重み w の辺を加えたときに初めてつながる x, y は、`f(x, y) = w` です。

だから、つながった部分の中に、まだ組になっていない A と B があれば、**すぐに組にする**のが一番よいです（待っても重みは大きくなるだけ）。

UnionFind の代表ごとに、「余っている A の個数 − 余っている B の個数」を持ちます。すぐ組にするので、余るのは片方だけです。

2つの部分をつなぐとき、片方が +3、もう片方が −2 なら、2組できます。符号が違うとき、`min(|a|, |b|) × w` を答えに足します。

## 小さい例で確認

入力
```text
4 4 3
1 3 2
3 4 1
2 4 5
1 4 4
1 1 3
4 4 2
```

出力
```text
8
```

(3, 4) が 1、(1, 4) が 2、(1, 2) が 5 で、合計 8 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, K = data[:3]
    edges = sorted(zip(data[5:3 + 3 * M:3], data[3:3 + 3 * M:3], data[4:3 + 3 * M:3]))
    rest = [0] * (N + 1)  # 余っている A の個数 − B の個数
    for a in data[3 + 3 * M:3 + 3 * M + K]:
        rest[a] += 1
    for b in data[3 + 3 * M + K:]:
        rest[b] -= 1
    parent = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    ans = 0
    for w, u, v in edges:
        u, v = find(u), find(v)
        if u == v:
            continue
        a, b = rest[u], rest[v]
        if a * b < 0:
            ans += min(abs(a), abs(b)) * w
        parent[u] = v
        rest[v] = a + b
    print(ans)


main()
```

計算量：O(M log M)

## 間違えやすいところ

- 同じ頂点が、A の中に何回も出てくることがあります。

## 覚えておきたいこと

「道の重みの最大」を最小にする問題は、**軽い辺からつなぐ**。つながったら、すぐに組にする。
