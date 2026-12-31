# ABC020 A - クイズ

[問題ページ](https://atcoder.jp/contests/abc020/tasks/abc020_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：条件分岐**

## 問題の要約

Q が 1 なら `ABC`、2 なら `chokudai` と出力してください。

## 考え方

Q の値で、出力を 2 つに分けます。

## 小さい例で確認

入力
```text
1
```

出力
```text
ABC
```

Q = 1 なので ABC です。

## コード

```python
Q = int(input())
if Q == 1:
    print("ABC")
else:
    print("chokudai")
```

計算量：O(1)

## 間違えやすいところ

- 大文字と小文字は区別されます。

## 覚えておきたいこと

2 通りに分けるなら `if` と `else`。
