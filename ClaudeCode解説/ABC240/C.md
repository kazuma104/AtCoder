# ABC240 C - Jumping Takahashi

[問題ページ](https://atcoder.jp/contests/abc240/tasks/abc240_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行ける場所の集合**

## 問題の要約

座標 0 から、i 回目に a_i か b_i だけ進むジャンプを N 回行います。ちょうど X に着けるか判定してください。

- N ≤ 100、a_i, b_i ≤ 100

## 考え方

「i 回ジャンプした後に、いる可能性のある場所」を**集合**で持ちます。

1回ごとに、集合の全部の場所から、`+a` と `+b` の両方を新しい集合に入れます。場所は最大でも10000なので、集合は大きくなりすぎません。

## 小さい例で確認

入力
```text
2 10
3 6
4 5
```

出力
```text
Yes
```

6 + 4 = 10 です。

## コード

```python
N, X = map(int, input().split())
places = {0}
for _ in range(N):
    a, b = map(int, input().split())
    places = {p + a for p in places} | {p + b for p in places}
print("Yes" if X in places else "No")
```

計算量：O(N × X)

## 間違えやすいところ

- 全部の選び方を試すと `2^100` 通りになります。

## 覚えておきたいこと

「ちょうど X にできるか」は、**行ける場所の集合**を順に更新する DP。
