# ABC320 B - Longest Palindrome

[問題ページ](https://atcoder.jp/contests/abc320/tasks/abc320_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：部分文字列を全部調べる**

## 問題の要約

文字列 S の続いた部分のうち、回文になる一番長いものの長さを求めてください。

- |S| ≤ 100

## 考え方

部分文字列は約 5000 通りです。全部作って、逆にしたものと同じかを調べます。

## 小さい例で確認

入力
```text
TOYOTA
```

出力
```text
5
```

TOYOT です。

## コード

```python
S = input()
best = 0
for i in range(len(S)):
    for j in range(i + 1, len(S) + 1):
        T = S[i:j]
        if T == T[::-1]:
            best = max(best, j - i)
print(best)
```

計算量：O(|S|³)

## 間違えやすいところ

- 1 文字は必ず回文なので、答えは 1 以上です。

## 覚えておきたいこと

短い文字列なら、**部分文字列を全部試せる**。
