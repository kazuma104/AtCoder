# ABC308 A - New Scheme

[問題ページ](https://atcoder.jp/contests/abc308/tasks/abc308_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3つの条件を全部調べる**

## 問題の要約

8 個の整数が、「小さい順（同じ値もよい）」「全部 100 以上 675 以下」「全部 25 の倍数」を全部満たすなら `Yes`、違えば `No` を出力してください。

## 考え方

小さい順かは、並べ替えたものと同じかで調べます。残りの 2 つは `all` で調べます。

## 小さい例で確認

入力
```text
125 175 250 300 400 525 600 650
```

出力
```text
Yes
```

3 つとも満たします。

## コード

```python
S = list(map(int, input().split()))
ok = S == sorted(S) and all(100 <= s <= 675 and s % 25 == 0 for s in S)
print("Yes" if ok else "No")
```

計算量：O(1)

## 間違えやすいところ

- となりと同じ値でもかまいません。

## 覚えておきたいこと

並んでいるかは `S == sorted(S)`。
