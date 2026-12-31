# ABC236 A - chukodai

[問題ページ](https://atcoder.jp/contests/abc236/tasks/abc236_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2文字を入れかえる**

## 問題の要約

文字列 S の a 文字目と b 文字目を入れかえて出力してください。

## 考え方

文字列は直接変えられないので、リストに直してから入れかえ、`join` でもどします。

## 小さい例で確認

入力
```text
chokudai
3 5
```

出力
```text
chukodai
```

o と u が入れかわります。

## コード

```python
S = list(input())
a, b = map(int, input().split())
S[a - 1], S[b - 1] = S[b - 1], S[a - 1]
print("".join(S))
```

計算量：O(1)

## 間違えやすいところ

- 番号は 1 から数えるので、1 を引きます。

## 覚えておきたいこと

文字列を変えたいときは、**リストにして `join`**。
