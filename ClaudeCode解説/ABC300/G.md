# ABC300 G - P-smooth number

[問題ページ](https://atcoder.jp/contests/abc300/tasks/abc300_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：素数を2つの組に分ける**

## 問題の要約

P 以下の素数だけを素因数に持つ、N 以下の正の整数はいくつありますか。

- N ≤ 10^16、P ≤ 100

## 考え方

条件に合う数は多すぎて、全部は作れません（20億個以上になることがある）。

そこで、素数を**2つの組**に分けます。条件に合う数は、

```
（1つ目の組の素数だけでできた数 a） × （2つ目の組の素数だけでできた数 b）
```

と、1通りに書けます。だから、a と b のリストを別々に作り、`a × b ≤ N` となる組の数を数えればよいです（**半分全列挙**）。

b のリストを小さい順に並べておけば、それぞれの a について、`N ÷ a` 以下の b の個数が二分探索で分かります。

### 分け方

片方だけが大きくならないように、「今、少ない方のリスト」に次の素数を加えていきます。小さい素数ほどリストが大きくなるので、大きい素数から順に加えます。すると、どちらも数百万個以下に収まります。

## 小さい例で確認

入力
```text
36 3
```

出力
```text
14
```

1, 2, 3, 4, 6, 8, 9, 12, 16, 18, 24, 27, 32, 36 です。

## コード

```python
import numpy as np

N, P = map(int, input().split())
primes = [p for p in range(2, P + 1) if all(p % q for q in range(2, p))]
lists = [np.array([1], dtype=np.int64), np.array([1], dtype=np.int64)]
for p in reversed(primes):
    k = 0 if len(lists[0]) <= len(lists[1]) else 1
    parts = [lists[k]]
    while True:  # p を 1 個、2 個、… と掛ける
        last = parts[-1]
        last = last[last <= N // p] * p
        if len(last) == 0:
            break
        parts.append(last)
    lists[k] = np.concatenate(parts)
a, b = lists
b.sort()
a.sort()
print(int(np.searchsorted(b, N // a, side="right").sum()))
```

計算量：O(L log L)（L はリストの長さ）

## 間違えやすいところ

- `a × b` を計算すると int64 をこえることがあります。`N ÷ a` とくらべます。

## 覚えておきたいこと

作れる数が多すぎるときは、**材料を2つに分けて、組で数える**。
