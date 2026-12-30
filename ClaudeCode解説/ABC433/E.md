# ABC433 E - Max Matrix 2

[問題ページ](https://atcoder.jp/contests/abc433/tasks/abc433_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きい数から順に置き、使えるマスをためておく**

## 問題の要約

N 行 M 列の表に、1〜N×M を1つずつ入れます。行 i の最大が X_i、列 j の最大が Y_j になるようにできるか判定し、できるなら1つ作ってください（N×M の合計は 2×10^5 以下）。

## 考え方

マス (i, j) には、X_i 以下で Y_j 以下の数しか入れられません。

**大きい数 v から順に**置きます。v まで来たとき、「X_i ≥ v の行」と「Y_j ≥ v の列」を**開いた**行・列とします。v を置けるのは、開いた行と開いた列が交わるマスだけです。

- v が X にも Y にもある（行 i と列 j）：(i, j) に置くしかない
- v が X だけにある（行 i）：行 i の、もう開いている列のどれかに置く。どれを選んでも、残りの個数は同じ
- v が Y だけにある：同じように、もう開いている行のどれかに置く
- どちらにもない：開いていて、まだ空いているマスのどれかに置く

空いているマスは、行や列が新しく開いたときに**スタック**に入れておき、必要なときに取り出します。置くマスがなければ No です。X の中（Y の中）に同じ数があるときも No です。

## 小さい例で確認

入力
```text
2
2 2
4 2
3 4
1 2
1
1 2
```

出力
```text
Yes
3 4
2 1
No
```

4 は (1, 2)、3 は (1, 1)、2 と 1 は 2 行目です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N, M = data[p], data[p + 1]
        X = data[p + 2:p + 2 + N]
        Y = data[p + 2 + N:p + 2 + N + M]
        p += 2 + N + M
        if len(set(X)) < N or len(set(Y)) < M:
            out.append("No")
            continue
        row = [-1] * (N * M + 1)
        column = [-1] * (N * M + 1)
        for i, x in enumerate(X):
            row[x] = i
        for j, y in enumerate(Y):
            column[y] = j
        rows, columns = [], []  # 開いた行と列
        free = []  # 空いているマス
        A = [0] * (N * M)
        ok = True
        for v in range(N * M, 0, -1):
            i, j = row[v], column[v]
            if i >= 0:
                for y in columns:
                    free.append(i * M + y)
            if j >= 0:
                for x in rows:
                    free.append(x * M + j)
            if i >= 0 and j >= 0:
                free.append(i * M + j)  # 最後に入れたので、次に取り出される
            elif (i >= 0 and not columns) or (j >= 0 and not rows):
                ok = False
                break
            if not free:
                ok = False
                break
            A[free.pop()] = v
            if i >= 0:
                rows.append(i)
            if j >= 0:
                columns.append(j)
        if ok:
            out.append("Yes")
            for i in range(N):
                out.append(" ".join(map(str, A[i * M:i * M + M])))
        else:
            out.append("No")
    print("\n".join(out))


main()
```

計算量：O(N M)

## 間違えやすいところ

- 行が開いた直後に取り出すマスは、必ずその行のマスです（スタックの一番上）。だから最大の条件が守られます。

## 覚えておきたいこと

最大が決まった表は、**大きい数から順に、置ける場所が増えていく**と考える。
