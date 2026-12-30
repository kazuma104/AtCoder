# ABC476 F - Chebyshev Cafe

[問題ページ](https://atcoder.jp/contests/abc476/tasks/abc476_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きい方の距離を、斜めの2つの距離に分ける**

## 問題の要約

N×N のマス (i, j) に、`(A_i × B_j) mod M` 人が住んでいます。マス (s, t) から (s', t') への交通費は `max(|s − s'|, |t − t'|)` です。全員が1つのマスへ集まるときの合計を、全部のマスについて求め、`（合計） + （マスの番号）` の XOR を答えてください。

- N ≤ 1500

## 考え方

次の式が成り立ちます。

```
max(|a|, |b|) = （ |a + b| + |a − b| ） ÷ 2
```

だから、`u = i + j`、`v = i − j` とすると、交通費は `（|u の差| + |v の差|） ÷ 2` です。u と v に**分かれました**。

- u ごとの人数を数え、「全員の |u の差| の合計」F(u) を、全部の u について求める
- v についても同じように G(v) を求める

マス (i, j) の合計は、`(F(i + j) + G(i − j)) ÷ 2` です。

u は `2N − 1` 種類だけなので、F は、そのまま掛けて足しても O(N²) です。numpy で計算します。

## 小さい例で確認

入力
```text
2 5
1 2
3 4
```

出力
```text
7
```

人数は (3, 4), (1, 3) です。どのマスへ集まっても 1 ずつなので、合計は 8, 7, 10, 8 で、番号を足すと 8, 8, 12, 11、XOR は 7 です。

## コード

```python
import numpy as np

N, M = map(int, input().split())
A = np.array(input().split(), dtype=np.int64)
B = np.array(input().split(), dtype=np.int64)
people = A[:, None] * B % M
i = np.arange(N)[:, None]
j = np.arange(N)
number = np.arange(2 * N - 1)


def spread(place):  # 場所ごとの、全員の距離の合計
    count = np.bincount(place.ravel(), people.ravel(), 2 * N - 1).astype(np.int64)
    return np.array([(count * np.abs(number - s)).sum() for s in range(2 * N - 1)])


u = i + j
v = i - j + N - 1
total = (spread(u)[u] + spread(v)[v]) // 2
print(np.bitwise_xor.reduce((total + i * N + j).ravel()))
```

計算量：O(N²)

## 間違えやすいところ

- 合計は 10^16 をこえることがあるので、小数ではなく整数で計算します。

## 覚えておきたいこと

「大きい方の距離」（8方向の距離）は、**45度回すと、2つの差の合計の半分**になる。
