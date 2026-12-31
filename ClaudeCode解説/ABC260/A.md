# ABC260 A - A Unique Letter

[問題ページ](https://atcoder.jp/contests/abc260/tasks/abc260_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1回だけの文字**

## 問題の要約

3 文字の文字列に、1 回だけ出てくる文字を 1 つ出力してください。なければ −1 を出力します。

## 考え方

文字ごとに `count` が 1 かを調べます。どれを答えてもよいので、最初に見つけたもので十分です。

## 小さい例で確認

入力
```text
pop
```

出力
```text
o
```

p は 2 回、o は 1 回です。

## コード

```python
S = input()
ans = -1
for c in S:
    if S.count(c) == 1:
        ans = c
        break
print(ans)
```

計算量：O(1)

## 間違えやすいところ

- 3 文字とも同じときは −1 です。

## 覚えておきたいこと

個数は `count`。
