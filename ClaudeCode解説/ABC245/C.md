# ABC245 C - Choose Elements

[問題ページ](https://atcoder.jp/contests/abc245/tasks/abc245_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前がAだったかBだったか**

## 問題の要約

各 i について、X_i を A_i か B_i のどちらかにします。隣り合う X の差を全部 K 以下にできるか判定してください。

- N ≤ 2×10^5

## 考え方

X_i を決めるとき、大事なのは「1つ前の値」だけです。だから、

- `a` = X_i = A_i とできるか
- `b` = X_i = B_i とできるか

だけを順に求めます。前の値（できるものだけ）との差が K 以下なら、できます。

## 小さい例で確認

入力
```text
3 2
1 5 3
4 8 9
```

出力
```text
Yes
```

4 → 5 → 3 とできます。

## コード

```python
N, K = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
possible = {A[0], B[0]}  # X_i としてできる値
for a, b in zip(A[1:], B[1:]):
    possible = {x for x in (a, b) if any(abs(x - p) <= K for p in possible)}
print("Yes" if possible else "No")
```

計算量：O(N)

## 間違えやすいところ

- 前から「近い方」を選ぶだけだと、後で困ることがあります。両方の可能性を残します。

## 覚えておきたいこと

選び方が2つずつなら、**できる状態の集合**を順に更新する。
