# ABC314 C - Rotate Colored Subsequence

[問題ページ](https://atcoder.jp/contests/abc314/tasks/abc314_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：色ごとに場所を集めて、1つずらす**

## 問題の要約

N 文字の文字列 S の各文字に、色 1〜M が付いています。色ごとに、その色の文字だけを右に1つずらします（一番右のものは一番左へ）。最後の文字列を答えてください。

- N ≤ 2×10^5

## 考え方

違う色の操作は、おたがいに関係しません。だから、色ごとに独立に考えられます。

色ごとに、場所のリスト `p_1, p_2, …, p_k` を作ります。すると、新しい文字列では、

- p_1 には、p_k の文字
- p_2 には、p_1 の文字
- …

が入ります。元の文字列は変えずに、新しい列に書き込めば、順番を気にしなくて済みます。

Python のリストでは、`p[i − 1]` で i = 0 のとき最後の要素になるので、そのまま書けます。

## 小さい例で確認

入力
```text
8 3
apzbqrcs
1 2 3 1 2 2 1 2
```

出力
```text
cszapqbr
```

色1は 1, 4, 7 文字目で、a, b, c が c, a, b になります。

## コード

```python
N, M = map(int, input().split())
S = input()
places = [[] for _ in range(M + 1)]
for i, c in enumerate(map(int, input().split())):
    places[c].append(i)
T = [""] * N
for p in places:
    for i in range(len(p)):
        T[p[i]] = S[p[i - 1]]
print("".join(T))
```

計算量：O(N)

## 間違えやすいところ

- 色ごとに S 全体を見ると、`N × M` で間に合いません。

## 覚えておきたいこと

グループごとの操作は、先に**グループごとの場所のリスト**を作る。
