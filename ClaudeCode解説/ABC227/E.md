# ABC227 E - Swap

[問題ページ](https://atcoder.jp/contests/abc227/tasks/abc227_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前から何文字目を使うか**

## 問題の要約

K, E, Y だけの文字列 S で、隣り合う文字の入れ替えを K 回まで行えます。作れる文字列は何種類ですか。

- |S| ≤ 30

## 考え方

### 必要な回数

作りたい文字列を前から順に決めていきます。次に `K` を置きたいなら、S の中でまだ使っていない K のうち**一番前のもの**を使います（同じ文字同士を追い越すのは無駄だから）。

そのための入れ替えの回数は、「その文字より前にある、まだ使っていない文字の数」です。

### DP

「K を a 個、E を b 個、Y を c 個使った」と決まれば、使った文字の場所も決まります。だから、

`dp[a][b][c][x]` = そこまでを x 回の入れ替えで作った文字列の数

とします。回数は最大でも 30×29÷2 = 435 回です。

## 小さい例で確認

入力
```text
KEY
1
```

出力
```text
3
```

KEY, EKY, KYE の3種類です。

## コード

```python
from collections import defaultdict

S = input()
K = int(input())
place = {c: [i for i, x in enumerate(S) if x == c] for c in "KEY"}
nk, ne, ny = (len(place[c]) for c in "KEY")


def cost(used, char):
    # 次に char を置くための、入れ替えの回数
    p = place[char][used[char]]
    # p より前で、まだ使っていない文字の数
    return sum(1 for c in "KEY" for q in place[c][used[c]:] if q < p)


dp = defaultdict(lambda: defaultdict(int))  # dp[(a, b, c)][回数]
dp[0, 0, 0][0] = 1
for a in range(nk + 1):
    for b in range(ne + 1):
        for c in range(ny + 1):
            used = {"K": a, "E": b, "Y": c}
            for char, to, ok in (("K", (a + 1, b, c), a < nk),
                                 ("E", (a, b + 1, c), b < ne),
                                 ("Y", (a, b, c + 1), c < ny)):
                if ok:
                    d = cost(used, char)
                    for x, ways in dp[a, b, c].items():
                        if x + d <= K:
                            dp[to][x + d] += ways
print(sum(dp[nk, ne, ny].values()))
```

計算量：O(|S|³ × |S|²)（実際はずっと少ない）

## 間違えやすいところ

- 回数が少なくて済む作り方だけを数えるので、同じ文字列を二重に数えません。

## 覚えておきたいこと

隣同士の入れ替えの最小回数は、**自分より前の、まだ使っていない文字の数**の合計。
