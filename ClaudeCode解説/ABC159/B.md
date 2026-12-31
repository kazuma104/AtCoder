# ABC159 B - String Palindrome

[問題ページ](https://atcoder.jp/contests/abc159/tasks/abc159_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3つの回文を調べる**

## 問題の要約

奇数の長さ N の文字列 S について、S 全体、真ん中より前、真ん中より後ろの 3 つが、どれも回文なら `Yes`、そうでなければ `No` を出力してください。

## 考え方

回文かを調べる関数を作り、3 回使います。

真ん中の場所は `N // 2`（0 から数える）なので、前は `S[:N//2]`、後ろは `S[N//2+1:]` です。

## 小さい例で確認

入力
```text
akasaka
```

出力
```text
Yes
```

`akasaka`, `aka`, `aka` です。

## コード

```python
def is_pal(s):
    return s == s[::-1]

S = input()
h = len(S) // 2
print("Yes" if is_pal(S) and is_pal(S[:h]) and is_pal(S[h + 1:]) else "No")
```

計算量：O(N)

## 間違えやすいところ

- 真ん中の 1 文字は、前にも後ろにも入りません。

## 覚えておきたいこと

何回も使う処理は、**関数にする**。
