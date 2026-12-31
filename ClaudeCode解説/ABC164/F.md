# ABC164 F - I hate Matrix Construction

[問題ページ](https://atcoder.jp/contests/abc164/tasks/abc164_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：桁ごとに行列を作る**

## 問題の要約

N×N の行列を作ります。それぞれの行・列について、全部の要素の「AND がちょうどこの値」か「OR がちょうどこの値」という条件があります。1つ作ってください（無理なら −1）。

- N ≤ 500、値は 2^64 未満

## 考え方

### 桁ごとに分ける

AND も OR も、2進数の桁ごとに独立しています。だから、64桁を別々に、0 と 1 の行列として作ります。

### 条件は2種類

ある桁について、

- **強い条件**：AND が 1 → 全部 1、OR が 0 → 全部 0
- **弱い条件**：AND が 0 → 0 が1つ以上、OR が 1 → 1 が1つ以上

弱い条件は「必要な値 w が1つ以上」と表せます（w は U や V の桁と同じ値です）。

### 作り方

1. 強い条件の行と列を、まず埋めます
2. 残りは、弱い行と弱い列が交わるマスだけです
   - 弱い行も弱い列も**2本以上**ある → 市松模様（0 と 1 を交互）に塗れば、どの行にも列にも 0 と 1 の両方が入り、全部満たされる
   - 弱い行が**1本だけ** → それぞれの弱い列で、強い行のおかげでもう満たされていれば、行の欲しい値を入れる。満たされていなければ、列の欲しい値を入れる
   - 弱い列が1本だけのときも、縦と横を入れ替えて同じ
3. 最後に、**全部の条件を確かめます**。満たさないものがあれば −1

それぞれの段階で「できるだけ満たす」ように選んでいるので、確かめて失敗すれば、作る方法はありません。

## 小さい例で確認

入力
```text
2
0 1
1 0
1 1
1 0
```

出力
```text
1 1
1 0
```

1行目は AND が 1 なので全部 1。2行目は OR が 1、1列目は OR が 1、2列目は AND が 0 です。

## コード

```python
import numpy as np

N = int(input())
S = np.array(input().split(), dtype=np.uint64)
T = np.array(input().split(), dtype=np.uint64)
U = np.array(input().split(), dtype=np.uint64)
V = np.array(input().split(), dtype=np.uint64)


def fill_single(a, line, others, want, other_want):
    # 弱い行が1本だけのとき。others は弱い列の番号
    for j in others:
        satisfied = np.any(np.delete(a[:, j], line) == other_want[j])
        a[line, j] = want if satisfied else other_want[j]


answer = np.zeros((N, N), dtype=np.uint64)
for k in range(64):
    k = np.uint64(k)
    u = (U >> k) & np.uint64(1)
    v = (V >> k) & np.uint64(1)
    a = np.zeros((N, N), dtype=np.uint64)
    strong_row = S != u  # AND が 1、または OR が 0
    strong_col = T != v
    a[strong_row, :] = u[strong_row][:, None]
    a[:, strong_col] = v[strong_col][None, :]

    rows = np.nonzero(~strong_row)[0]  # 弱い行
    cols = np.nonzero(~strong_col)[0]  # 弱い列
    if len(rows) >= 2 and len(cols) >= 2:
        pattern = np.add.outer(np.arange(len(rows)), np.arange(len(cols))) % 2
        a[np.ix_(rows, cols)] = pattern.astype(np.uint64)  # 市松模様
    elif len(rows) == 1:
        fill_single(a, rows[0], cols, u[rows[0]], v)
    elif len(cols) == 1:
        fill_single(a.T, cols[0], rows, v[cols[0]], u)
    answer |= a << k

row_value = np.where(S == 0, np.bitwise_and.reduce(answer, axis=1), np.bitwise_or.reduce(answer, axis=1))
col_value = np.where(T == 0, np.bitwise_and.reduce(answer, axis=0), np.bitwise_or.reduce(answer, axis=0))
if (row_value == U).all() and (col_value == V).all():
    for row in answer.tolist():
        print(*row)
else:
    print(-1)
```

計算量：O(64 × N²)

## 間違えやすいところ

- 強い行と強い列がぶつかる場合は、後から書いた方が残るので、最後の確認で必ず見つかります。

## 覚えておきたいこと

AND・OR の問題は**桁ごと**に分け、「全部」と「1つ以上」の条件に言い換える。
