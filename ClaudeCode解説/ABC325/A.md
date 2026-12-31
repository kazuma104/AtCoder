# ABC325 A - Takahashi san

[問題ページ](https://atcoder.jp/contests/abc325/tasks/abc325_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：名字に san をつける**

## 問題の要約

名字 S と名前 T が与えられます。`名字 san` を出力してください。

## 考え方

1 つ目だけを使います。`print` にカンマで並べると、間に空白が入ります。

## 小さい例で確認

入力
```text
Takahashi Chokudai
```

出力
```text
Takahashi san
```

名字だけを使います。

## コード

```python
S, T = input().split()
print(S, "san")
```

計算量：O(1)

## 間違えやすいところ

- 空白を忘れないようにします。

## 覚えておきたいこと

`print(a, b)` は空白区切り。
