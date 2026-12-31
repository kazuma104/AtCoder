# ABC467 B - Keep the Change

[問題ページ](https://atcoder.jp/contests/abc467/tasks/abc467_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：受け取らなかったお釣りの合計**

## 問題の要約

N 軒の店で A_i 円の商品に B_i 円払いました。`keep` ならお釣りを受け取らず、`take` なら受け取りました。いつも受け取った場合とくらべて、いくら損したか求めてください。

## 考え方

損したのは、`keep` のときのお釣り `B − A` の合計です。

## 小さい例で確認

入力
```text
2
50 100 keep
30 40 take
```

出力
```text
50
```

1 軒目の 50 円です。

## コード

```python
ans = 0
for _ in range(int(input())):
    A, B, S = input().split()
    if S == "keep":
        ans += int(B) - int(A)
print(ans)
```

計算量：O(N)

## 間違えやすいところ

- 最初の 10000 円は、答えに関係ありません。

## 覚えておきたいこと

差を求める問題は、**違うところだけ**足す。
