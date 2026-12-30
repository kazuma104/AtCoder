# ABC438 E - Heavy Buckets

[問題ページ](https://atcoder.jp/contests/abc438/tasks/abc438_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2倍ずつ進む表で、水の量も足す**

## 問題の要約

N 人がバケツを1つずつ持っています。1回の操作で、人 i は、持っているバケツ全部に水を i ずつ入れて、人 A_i に渡します。Q 回、「T 回の操作の後、最初に人 B が持っていたバケツの水の量」を答えてください。

- N, Q ≤ 2×10^5、T ≤ 10^9

## 考え方

バケツは、`B → A_B → A_{A_B} → …` と渡っていきます。水の量は、通った T 人の番号の合計です。

T が大きいので、**ダブリング**を使います。人 v から始めて `2^k` 回の操作をしたときの、

- `to_k[v]` = 行き先
- `sum_k[v]` = 入る水の量

を、k = 0 から順に作ります。

```
to_{k+1}[v] = to_k[ to_k[v] ]
sum_{k+1}[v] = sum_k[v] + sum_k[ to_k[v] ]
```

質問は、T を2進数で見て、1 の桁の分だけ進みます。質問を先に全部読んでおけば、桁ごとに、全部の質問をまとめて numpy で進められ、表も今の桁の分だけ持てばよいです。

## 小さい例で確認

入力
```text
3 2
2 3 2
1 1
4 1
```

出力
```text
1
8
```

1 → 2 → 3 → 2 と渡るので、1 + 2 + 3 + 2 です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, Q = int(data[0]), int(data[1])
to = data[2:2 + N] - 1
total = np.arange(1, N + 1)
T = data[2 + N::2].copy()
now = data[3 + N::2] - 1
water = np.zeros(Q, dtype=np.int64)
while T.any():
    go = np.flatnonzero(T & 1)
    water[go] += total[now[go]]
    now[go] = to[now[go]]
    total = total + total[to]
    to = to[to]
    T >>= 1
print("\n".join(map(str, water.tolist())))
```

計算量：O((N + Q) log T)

## 間違えやすいところ

- 水の量は 2×10^14 まで大きくなります（64 ビットの整数で足ります）。

## 覚えておきたいこと

「同じ移動を何億回も」は**ダブリング**。行き先と一緒に、合計も持つ。
