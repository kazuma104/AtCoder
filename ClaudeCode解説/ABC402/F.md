# ABC402 F - Path to Integer

[問題ページ](https://atcoder.jp/contests/abc402/tasks/abc402_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：真ん中の対角線で、前半と後半に分ける**

## 問題の要約

N×N のマスに 1〜9 の数字があります。左上から右下へ、右か下に進みながら数字をつなげて読んだ `2N − 1` 桁の数を、M で割った余りの最大を求めてください。

- N ≤ 20、M ≤ 10^9

## 考え方

道は `C(38, 19)` = 約350億通りあり、全部は試せません。そこで、**真ん中の対角線**（`i + j = N − 1` のマス）で、前半と後半に分けます（**半分全列挙**）。

- 前半：左上から対角線まで。全部で `2^{N−1}` ≒ 52万通り
- 後半：対角線の次から右下まで。同じく 52万通り

対角線のマスごとに、前半の余りの一覧 P（`10^{N−1}` を掛けておく）と、後半の余りの一覧 Q を作ります。`(p + q) mod M` を最大にするには、p ごとに、

- `p + q < M` となる最大の q（二分探索）
- または、一番大きい q（`p + q ≥ M` なら M を引く）

を調べれば十分です。

## 小さい例で確認

入力
```text
2 100000
1 2
3 4
```

出力
```text
134
```

124 と 134 の大きい方です。

## コード

```python
import numpy as np

N, M = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(N)]
# front[i] = 行 i のマスまで来たときの、余りの一覧
front = [np.array([A[0][0] % M], dtype=np.int64)]
for d in range(1, N):
    new = []
    for i in range(d + 1):
        parts = []
        if i > 0:
            parts.append(front[i - 1])
        if i < d:
            parts.append(front[i])
        new.append((np.concatenate(parts) * 10 + A[i][d - i]) % M)
    front = new
# back[i] = 行 i のマスから右下までの、余りの一覧（自分の数字を含む）
back = {N - 1: np.array([A[N - 1][N - 1] % M], dtype=np.int64)}
power = 1
for d in range(2 * N - 3, N - 1, -1):
    power = power * 10 % M
    new = {}
    for i in range(d - N + 1, N):
        parts = [back[k] for k in (i, i + 1) if k in back]
        new[i] = (np.concatenate(parts) + A[i][d - i] * power) % M
    back = new
best = 0
power = pow(10, N - 1, M)
for i in range(N):
    p = front[i] * power % M
    if N == 1:
        q = np.zeros(1, dtype=np.int64)
    else:
        q = np.concatenate([back[k] for k in (i, i + 1) if k in back])
    q.sort()
    k = np.searchsorted(q, M - p) - 1  # p + q < M となる最大の q
    best = max(best, int(((p + q[k]) % M).max()))  # k = -1 なら、一番大きい q になる
    best = max(best, int(((p + q[-1]) % M).max()))
print(best)
```

計算量：O(2^N × N)

## 間違えやすいところ

- 対角線のマスの数字は、前半にだけ入れます。

## 覚えておきたいこと

道の全列挙が多すぎるときは、**真ん中で分けて、両方を合わせる**。余りの最大は二分探索。
