# ABC214 B - How many?

[問題ページ](https://atcoder.jp/contests/abc214/tasks/abc214_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3つの数を全部試す**

## 問題の要約

0 以上の整数 a, b, c で、`a + b + c ≤ S` かつ `a × b × c ≤ T` となる組の個数を求めてください。

- S ≤ 100

## 考え方

S が 100 以下なので、全部試しても約 17 万通りです。c の範囲を `S − a − b` までにすれば、和の条件は自動的に守られます。

## 小さい例で確認

入力
```text
1 0
```

出力
```text
4
```

(0,0,0) と、1 つだけ 1 の 3 通りです。

## コード

```python
S, T = map(int, input().split())
ans = 0
for a in range(S + 1):
    for b in range(S - a + 1):
        for c in range(S - a - b + 1):
            if a * b * c <= T:
                ans += 1
print(ans)
```

計算量：O(S³)

## 間違えやすいところ

- 0 も数えます。

## 覚えておきたいこと

範囲を絞ると、**調べる条件が減る**。
