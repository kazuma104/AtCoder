# ABC288 A - Many A+B Problems

[問題ページ](https://atcoder.jp/contests/abc288/tasks/abc288_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：N 回足し算する**

## 問題の要約

N 組の整数 A_i, B_i について、和を 1 行ずつ出力してください。

## 考え方

N 回くり返して、読んで、足して、出力します。

## 小さい例で確認

入力
```text
2
3 5
2 -6
```

出力
```text
8
-4
```

1 組ずつ足します。

## コード

```python
for _ in range(int(input())):
    A, B = map(int, input().split())
    print(A + B)
```

計算量：O(N)

## 間違えやすいところ

- マイナスの数もあります。

## 覚えておきたいこと

くり返しの中で、読む・計算・出力。
