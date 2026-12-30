# ABC253 F - Operations on a Matrix

[問題ページ](https://atcoder.jp/contests/abc253/tasks/abc253_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：書きかえた時からの増え分**

## 問題の要約

N×M の行列（最初は全部 0）に、「l〜r 列目の全部に x を足す」「i 行目を全部 x にする」「(i, j) の値を答える」を Q 回行います。

- N, M, Q ≤ 2×10^5

## 考え方

i 行目が最後に「全部 x」になった時刻を t とすると、今の (i, j) の値は、

```
x + (j 列目に、時刻 t より後に足された合計)
 = x + (j 列目の今までの合計) − (時刻 t での j 列目の合計)
```

「時刻 t での j 列目の合計」は、後からでは分かりません。そこで、**質問を先に全部読んで**おき、「時刻 t に、j 列目の合計を調べる」という予定を作っておきます。その後、時刻の順に処理しながら調べます。

列の「範囲に足す・1か所の値を知る」は、**BIT** でできます（l に +x、r+1 に −x を入れて、j までの合計をとる）。

## 小さい例で確認

入力
```text
2 2 5
1 1 2 5
2 1 3
1 2 2 4
3 1 2
3 2 2
```

出力
```text
7
9
```

1行目は 3 になった後に 4 が足されて 7 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, Q = data[:3]
    queries = []
    pos = 3
    last = [-1] * (N + 1)  # 行ごとの、最後に書きかえた時刻
    plan = [[] for _ in range(Q)]  # 時刻 t に調べる質問
    for q in range(Q):
        if data[pos] == 1:
            queries.append(data[pos:pos + 4])
            pos += 4
        else:
            t, i, x = data[pos:pos + 3]
            queries.append((t, i, x))
            pos += 3
            if t == 2:
                last[i] = q
            elif last[i] >= 0:
                plan[last[i]].append(q)

    bit = [0] * (M + 2)

    def add(i, x):
        while i <= M + 1:
            bit[i] += x
            i += i & -i

    def get(j):  # j 列目の今までの合計
        s = 0
        while j > 0:
            s += bit[j]
            j -= j & -j
        return s

    base = [0] * Q  # 質問ごとの「x − 時刻 t での合計」
    for q in range(Q):
        query = queries[q]
        if query[0] == 1:
            _, l, r, x = query
            add(l, x)
            add(r + 1, -x)
        elif query[0] == 2:
            for p in plan[q]:
                base[p] = query[2] - get(queries[p][2])
        else:
            print(base[q] + get(query[2]))


main()
```

計算量：O((N + Q) log M)

## 間違えやすいところ

- 一度も書きかえられていない行は、最初の 0 から始まります。

## 覚えておきたいこと

「昔の値」が必要なら、**質問を先に読んで、その時刻に調べる予定**を作る。
