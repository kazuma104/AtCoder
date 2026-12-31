# ABC247 E - Max Min

[問題ページ](https://atcoder.jp/contests/abc247/tasks/abc247_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：右端を決めて、最後に出た場所を見る**

## 問題の要約

数列 A の区間 [L, R] で、最大値がちょうど X、最小値がちょうど Y のものは何個ありますか。

- N ≤ 2×10^5

## 考え方

右端 R を1つずつ進めながら、条件を満たす左端 L の個数を数えます。必要なのは次の3つです。

- `bad` = X より大きいか、Y より小さい数が最後に出た場所。L はこれより右でなければならない
- `lastX` = X が最後に出た場所。L はこれ以下
- `lastY` = Y が最後に出た場所。L はこれ以下

だから、L の個数は `min(lastX, lastY) − bad`（マイナスなら 0）です。

## 小さい例で確認

入力
```text
4 3 1
1 2 3 1
```

出力
```text
4
```

[1,3], [1,4], [2,4], [3,4] の4つです。

## コード

```python
N, X, Y = map(int, input().split())
A = list(map(int, input().split()))
bad = last_x = last_y = -1
ans = 0
for i, a in enumerate(A):
    if a > X or a < Y:
        bad = i
    if a == X:
        last_x = i
    if a == Y:
        last_y = i
    ans += max(0, min(last_x, last_y) - bad)
print(ans)
```

計算量：O(N)

## 間違えやすいところ

- X = Y のこともあるので、`elif` ではなく別々の `if` にします。

## 覚えておきたいこと

区間の個数は、**右端を決めて、左端の範囲**を数える。
