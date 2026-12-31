# ABC261 G - Replace

[問題ページ](https://atcoder.jp/contests/abc261/tasks/abc261_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1文字が区間になる最小の費用**

## 問題の要約

文字列 S から始めて、「文字 C_i を1つ選んで文字列 A_i に置きかえる」操作（1円）を何度でもできます。S を T にする最小の費用を求めてください（無理なら −1）。

- 長さ ≤ 50、K ≤ 50

## 考え方

S の1文字1文字は、最後に T の中の**続いた区間**になります。そこで、**区間 DP** をします。

### 2つの DP

- `D[l][r][c]` = 1文字 c を、T の l〜r−1 文字目にする最小の費用
- `F[l][r][k][j]` = 文字列 A_k の先頭 j 文字を、T の l〜r−1 文字目にする最小の費用

F は、j 文字目が受け持つ区間の始まり m を全部試します。

```
F[l][r][k][j] = min_m ( F[l][m][k][j−1] + D[m][r][A_k の j 文字目] )
```

j ≥ 2 なら、どちらの区間も今より短いので、短い区間から順に計算できます。

D は、「c を A_k に置きかえる（1円）→ A_k が区間になる」です。

### 1文字から1文字への置きかえ

A_k が1文字のときは、区間が短くならず、順番に計算できません。そこで、文字から文字への置きかえの最小費用を、先に**ワーシャル・フロイド法**で求めておき、最後にまとめて使います。

S も「A_0」として、いっしょに計算します。m についての最小は、numpy でまとめて計算します。

## 小さい例で確認

入力
```text
ab
aab
2
a aa
b a
```

出力
```text
1
```

a を aa に置きかえます。

## コード

```python
import numpy as np

S = input()
T = input()
n = len(T)
K = int(input())
INF = 10**12
strings = [S]
change = np.full((26, 26), INF, dtype=np.int64)  # 1 文字から 1 文字への費用
np.fill_diagonal(change, 0)
rules = [[] for _ in range(26)]  # 2 文字以上になる置きかえ
for _ in range(K):
    c, a = input().split()
    c = ord(c) - 97
    if len(a) == 1:
        change[c, ord(a) - 97] = 1
    else:
        rules[c].append(len(strings))
        strings.append(a)
for k in range(26):
    change = np.minimum(change, change[:, k, None] + change[k])

longest = max(map(len, strings))
# code[k][j] = A_k の j 文字目。文字がない所は 26（費用は無限）
code = np.full((len(strings), longest), 26)
for k, s in enumerate(strings):
    for j, ch in enumerate(s):
        code[k, j] = ord(ch) - 97

D = np.full((n + 1, n + 1, 27), INF, dtype=np.int64)
F = np.full((n + 1, n + 1, len(strings), longest), INF, dtype=np.int64)  # j は 0 から
for length in range(1, n + 1):
    for l in range(n - length + 1):
        r = l + length
        direct = np.full(26, INF, dtype=np.int64)
        if length == 1:
            direct[ord(T[l]) - 97] = 0
        else:
            left = F[l, l + 1:r, :, :-1]
            right = D[l + 1:r, r][:, code[:, 1:]]
            F[l, r, :, 1:] = np.minimum((left + right).min(axis=0), INF)
            for c in range(26):
                for k in rules[c]:
                    direct[c] = min(direct[c], F[l, r, k, len(strings[k]) - 1] + 1)
        D[l, r, :26] = np.minimum((change + direct).min(axis=1), INF)
        F[l, r, :, 0] = D[l, r][code[:, 0]]  # 1 文字目だけで区間全部
ans = int(F[0, n, 0, len(S) - 1])
print(ans if ans < INF else -1)
```

計算量：O(|T|³ × (A の長さの合計))

## 間違えやすいところ

- 1文字から1文字への置きかえは、輪になることがあるので、別に処理します。

## 覚えておきたいこと

「1文字が文字列にふくらむ」問題は、**1文字が区間を受け持つ区間 DP**。
