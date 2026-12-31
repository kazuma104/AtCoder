# ABC340 B - Append

[問題ページ](https://atcoder.jp/contests/abc340/tasks/abc340_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：後ろから k 番目**

## 問題の要約

空の列に、Q 個の命令を行います。`1 x` は最後に x を加える、`2 k` は後ろから k 番目の値を出力する、です。

## 考え方

加えるのは `append`、後ろから k 番目は `A[-k]` です。

## 小さい例で確認

入力
```text
5
1 20
1 30
2 1
1 40
2 3
```

出力
```text
30
20
```

20, 30 のときの最後は 30 です。

## コード

```python
A = []
for _ in range(int(input())):
    t, x = map(int, input().split())
    if t == 1:
        A.append(x)
    else:
        print(A[-x])
```

計算量：O(Q)

## 間違えやすいところ

- `A[-1]` が最後なので、1 を引いたりしません。

## 覚えておきたいこと

後ろからの番号は**マイナス**で書く。
