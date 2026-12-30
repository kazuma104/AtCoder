# ABC377 E - Permute K times 2

[問題ページ](https://atcoder.jp/contests/abc377/tasks/abc377_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：進む数が毎回2倍になる**

## 問題の要約

順列 P に対して、「全部の i で同時に、P_i を P_{P_i} に変える」を K 回行った後の P を求めてください。

- N ≤ 2×10^5、K ≤ 10^18

## 考え方

矢印 `i → P_i` を考えます。最初の P は「1つ進む」です。1回の操作で「P で進んだ先から、もう1回 P で進む」ので、「2つ進む」になります。次は「4つ進む」です。

つまり、K 回行うと、**2^K 個進む**ことになります。

順列の矢印は、いくつかの輪に分かれます。長さ L の輪では、`2^K` を L で割った余りだけ進めばよいです。余りは `pow(2, K, L)` で速く計算できます。

輪の頂点を順番に並べておけば、進んだ先がすぐに分かります。

## 小さい例で確認

入力
```text
6 3
5 6 3 1 2 4
```

出力
```text
6 1 3 2 4 5
```

公式の例と同じです。

## コード

```python
N, K = map(int, input().split())
P = [int(p) - 1 for p in input().split()]
ans = [-1] * N
for s in range(N):
    if ans[s] >= 0:
        continue
    cycle = [s]
    v = P[s]
    while v != s:
        cycle.append(v)
        v = P[v]
    L = len(cycle)
    step = pow(2, K, L)
    for i, v in enumerate(cycle):
        ans[v] = cycle[(i + step) % L] + 1
print(*ans)
```

計算量：O(N + 輪の数 × log K)

## 間違えやすいところ

- 「K 個進む」ではなく「2^K 個進む」です。

## 覚えておきたいこと

「自分自身に代入」は、**進む数が2倍**になる。順列は輪に分けて余りで計算する。
