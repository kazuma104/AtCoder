# ABC344 B - Delimiter

[問題ページ](https://atcoder.jp/contests/abc344/tasks/abc344_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：0 が来るまで読む**

## 問題の要約

個数の分からない整数が、1 行に 1 つずつ与えられ、最後だけ 0 です。逆の順に出力してください。

## 考え方

0 が来るまで読んで、リストに加えます。その後、逆の順に出力します。

## 小さい例で確認

入力
```text
3
2
1
0
```

出力
```text
0
1
2
3
```

0 から先に出力します。

## コード

```python
A = []
while True:
    a = int(input())
    A.append(a)
    if a == 0:
        break
for a in A[::-1]:
    print(a)
```

計算量：O(N)

## 間違えやすいところ

- 0 も出力に入れます。

## 覚えておきたいこと

終わりの印まで読むのは `while True` と `break`。
