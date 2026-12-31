# ABC475 E - Quiz Competition: Qualifiers

[問題ページ](https://atcoder.jp/contests/abc475/tasks/abc475_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：未確定の人は、いつも「同じ正誤の並び」の人たち**

## 問題の要約

N 人が K 問の o/x クイズに答えました。1問ずつ見て、「予選通過者 + 未確定者のうちの正解者」が M 人以下なら、その正解者を通過にし、そうでなければ、不正解者を脱落にします。「1人の1つの答えを逆にする。その後、その人が通過するか」という質問に、Q 回答えてください。

- N ≤ 3×10^4、K ≤ 200、Q ≤ 5×10^4

## 考え方

### 未確定者の形

どの問題の後も、残る未確定者は、「全員が正解」か「全員が不正解」です。だから、未確定者は、いつも**今までの正誤の並びが、ある決まった列と同じ人たち**です。質問ごとに、その列は1問ずつ伸びていきます。

### 質問を全部まとめて進める

1問ずつ、全部の質問を同時に進めます。必要なのは、「質問 q の時点で、列が同じ人の中の、正解者の数」です。

答えを変えるたびに、新しい「版」ができると考えます（N + Q 個）。質問 q の時点の人は、

```
（q までに作られた版） − （q までに古くなった版）
```

です。作られた順に並べた列と、古くなった順に並べた列を用意すれば、どちらも、「先頭から何個か」になります。

### ウェーブレット行列と同じ動かし方

問題ごとに、版の列を「不正解を前、正解を後ろ」に、順番を変えずに分けます。すると、質問ごとの「列が同じ版」は、いつも**続いた区間** [l, r) のままです。区間の中の正解の個数は、累積和の差で求まります。

これを、numpy で K 回くり返します。1 回は O(N + Q) です。

## 小さい例で確認

入力
```text
3 1 2
oo
oo
ox
xx
2
2 2
1 1
```

出力
```text
No
No
```

1 回目の後は oo, oo, xx で、どの問題でも正解者が 2 人なので、だれも通過しません。

## コード

```python
import sys
import numpy as np


def main():
    data = sys.stdin.buffer.read().split()
    N, M, K = int(data[0]), int(data[1]), int(data[2])
    T = np.frombuffer(data[3], dtype=np.uint8)
    S = np.frombuffer(b"".join(data[4:4 + N]), dtype=np.uint8).reshape(N, K)
    Q = int(data[4 + N])
    query = np.array(data[5 + N:], dtype=np.int64).reshape(Q, 2) - 1
    correct = np.empty((N + Q, K), dtype=np.uint8)  # 版ごとの正誤
    correct[:N] = S == T
    now = list(range(N))  # 人ごとの、今の版
    old = np.empty(Q, dtype=np.int64)  # 質問 q で古くなった版
    for q, (i, j) in enumerate(query.tolist()):
        v = now[i]
        old[q] = v
        correct[N + q] = correct[v]
        correct[N + q, j] ^= 1
        now[i] = N + q
    correct = correct.T.copy()

    zero = np.zeros(Q, dtype=np.int64)
    # （版の列、質問ごとの区間 l, r）を、作られた順と古くなった順で
    lists = [[np.arange(N + Q), zero, np.arange(N + 1, N + Q + 1)], [old, zero, np.arange(1, Q + 1)]]
    passed = np.zeros(Q, dtype=np.int64)
    alive = np.ones(Q, dtype=bool)  # 質問の人が未確定か
    result = np.zeros(Q, dtype=bool)
    for k in range(K):
        row = correct[k]
        ranks = []
        for v, l, r in lists:
            b = row[v]
            c = np.zeros(len(v) + 1, dtype=np.int64)
            np.cumsum(b, out=c[1:])
            ranks.append((b, c, c[l], c[r]))
        good = (ranks[0][3] - ranks[0][2]) - (ranks[1][3] - ranks[1][2])
        enter = passed + good <= M  # 正解者を通過にする
        passed += np.where(enter, good, 0)
        mine = row[N:].astype(bool)
        result |= alive & enter & mine
        alive &= mine != enter
        for z, (b, c, x, y) in zip(lists, ranks):
            v, l, r = z
            zeros = len(v) - c[-1]
            z[0] = np.concatenate((v[b == 0], v[b == 1]))
            z[1] = np.where(enter, l - x, zeros + x)
            z[2] = np.where(enter, r - y, zeros + y)
    print("\n".join(["Yes" if x else "No" for x in result.tolist()]))


main()
```

計算量：O(K (N + Q))

## 間違えやすいところ

- 質問ごとに最初から数え直すと、`Q × K × N` になってしまいます。

## 覚えておきたいこと

たくさんの質問に同じ手順を行うときは、**手順の1歩ごとに、全部の質問をまとめて**進める。
