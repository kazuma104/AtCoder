# ABC105 B - Cakes and Donuts

[問題ページ](https://atcoder.jp/contests/abc105/tasks/abc105_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：個数を全部試す**

## 問題の要約

1 個 4 ドルのケーキと、1 個 7 ドルのドーナツがあります。合計をちょうど N ドルにできるなら `Yes`、できないなら `No` を出力してください。

- N ≤ 100

## 考え方

ケーキの個数は 25 個まで、ドーナツは 14 個までなので、組み合わせを全部試します。

## 小さい例で確認

入力
```text
11
```

出力
```text
Yes
```

4 + 7 = 11 です。

## コード

```python
N = int(input())
ok = any(4 * a + 7 * b == N for a in range(26) for b in range(15))
print("Yes" if ok else "No")
```

計算量：O(1)

## 間違えやすいところ

- どちらかが 0 個でもかまいません。

## 覚えておきたいこと

個数が少なければ、**全部の組を試す**。
