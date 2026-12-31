# ABC275 F - Erase Subarrays

[問題ページ](https://atcoder.jp/contests/abc275/tasks/abc275_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最後の数を残したかどうか**

## 問題の要約

数列 A から、「続いた部分を削除する」操作を何回か行い、合計をちょうど x にします。x = 1〜M のそれぞれについて、最小の操作回数を求めてください（無理なら −1）。

- N, M ≤ 3000

## 考え方

残す数と消す数を決めると、必要な操作の回数は「消す数の、**続いたかたまりの個数**」です。

前から順に決めていきます。状態は、

- `keep[s]` = 最後の数を残して、残した合計が s のときの、最小の回数
- `cut[s]` = 最後の数を消して、残した合計が s のときの、最小の回数

次の数 a について、

- 残す：`keep[s + a] = min(keep[s], cut[s])`
- 消す：`cut[s] = min(cut[s], keep[s] + 1)`（残した後に消し始めるときだけ、1回増える）

合計は M までで十分です。numpy でまとめて計算します。

## 小さい例で確認

入力
```text
4 5
1 2 3 4
```

出力
```text
1
2
1
1
1
```

2 だけを残すには、前と後ろを消すので2回です。

## コード

```python
import numpy as np

N, M = map(int, input().split())
A = list(map(int, input().split()))
INF = 10**9
keep = np.full(M + 1, INF)
cut = np.full(M + 1, INF)
keep[0] = 0  # 最初は「消していない」状態
for a in A:
    best = np.minimum(keep, cut)
    cut = np.minimum(cut, keep + 1)
    keep = np.full(M + 1, INF)
    if a <= M:
        keep[a:] = best[:M + 1 - a]
ans = np.minimum(keep, cut)[1:]
ans[ans >= INF] = -1
print("\n".join(map(str, ans.tolist())))
```

計算量：O(NM)

## 間違えやすいところ

- cut を更新するとき、更新する前の keep を使います。

## 覚えておきたいこと

「続いたかたまりの数」が費用なら、**1つ前をどうしたか**を状態に入れる。
