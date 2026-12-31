# ABC288 D - Range Add Query

[問題ページ](https://atcoder.jp/contests/abc288/tasks/abc288_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：番号を K で割った余りごとの合計**

## 問題の要約

数列の「続いた K 個に同じ数 c を足す」操作を何回でもして、全部を 0 にできるものを良い数列とします。Q 個の区間 [l, r] について、A の l〜r 番目が良い数列か判定してください。

- N, Q ≤ 2×10^5、K ≤ 10

## 考え方

続いた K 個の番号を K で割った余りは、`0, 1, …, K−1` が**ちょうど1個ずつ**です。

だから、余りごとの合計を `s_0, s_1, …, s_{K−1}` とすると、1回の操作で、全部の合計が同じだけ増えます。つまり、**合計同士の差は変わりません**。

全部 0 にできるなら、最後は合計が全部 0（全部同じ）なので、最初も**全部同じ**でなければなりません。

逆に、全部同じなら、左から順に 0 にしていくと、最後に残った K − 1 個も、全部 0 になります（最後の方では、余りごとに1つずつしか残っていないから）。

余りごとの累積和を作っておけば、どの区間の合計もすぐに分かります。

## 小さい例で確認

入力
```text
5 3
3 -1 1 -2 2
2
1 5
2 4
```

出力
```text
Yes
No
```

1つ目は、余りごとの合計が 3 − 2 = 1、−1 + 2 = 1、1 で、全部同じです。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, K = int(data[0]), int(data[1])
A = data[2:2 + N]
queries = data[3 + N:].reshape(-1, 2)
l, r = queries[:, 0] - 1, queries[:, 1]
ok = np.ones(len(l), dtype=bool)
index = np.arange(N)
for k in range(K):
    part = np.where(index % K == k, A, 0)
    total = np.concatenate([[0], np.cumsum(part)])
    s = total[r] - total[l]
    if k == 0:
        base = s
    else:
        ok &= s == base
print("\n".join(np.where(ok, "Yes", "No").tolist()))
```

計算量：O((N + Q)K)

## 間違えやすいところ

- 余りは、区間の始まりからではなく、全体の番号で考えてよいです（全部同じかどうかは変わらない）。

## 覚えておきたいこと

操作しても**変わらないもの**（ここでは合計の差）を見つける。
