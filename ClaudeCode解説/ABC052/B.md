# ABC052 B - Increment Decrement

[問題ページ](https://atcoder.jp/contests/abc052/tasks/abc052_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：今までの最大を覚える**

## 問題の要約

最初 x = 0 です。文字列 S を前から見て、`I` なら x を 1 増やし、`D` なら 1 減らします。途中（最初と最後も含む）での x の最大を求めてください。

## 考え方

今の値 `x` と、今までの最大 `best` を持ちます。1 回動くたびに、`best = max(best, x)` と直します。

最初の 0 も含むので、best は 0 から始めます。

## 小さい例で確認

入力
```text
5
IIDID
```

出力
```text
2
```

0, 1, 2, 1, 2, 1 と変わります。

## コード

```python
N = int(input())
x = 0
best = 0
for c in input():
    if c == "I":
        x += 1
    else:
        x -= 1
    best = max(best, x)
print(best)
```

計算量：O(N)

## 間違えやすいところ

- 最後の値ではなく、途中の最大です。全部 `D` なら、答えは最初の 0 です。

## 覚えておきたいこと

途中の最大は、**動くたびに `max` で直す**。
