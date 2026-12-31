# ABC244 A - Last Letter

[問題ページ](https://atcoder.jp/contests/abc244/tasks/abc244_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最後の文字**

## 問題の要約

長さ N の文字列の、最後の文字を出力してください。

## 考え方

`S[-1]` です。

## 小さい例で確認

入力
```text
5
abcde
```

出力
```text
e
```

最後は e です。

## コード

```python
N = int(input())
print(input()[-1])
```

計算量：O(1)

## 間違えやすいところ

- N を読み飛ばすのを忘れないようにします。

## 覚えておきたいこと

最後は `[-1]`。
