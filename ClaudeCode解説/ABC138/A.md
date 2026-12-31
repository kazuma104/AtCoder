# ABC138 A - Red or Not

[問題ページ](https://atcoder.jp/contests/abc138/tasks/abc138_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：条件で出力を変える**

## 問題の要約

a が 3200 以上なら文字列 s を、そうでなければ `red` を出力してください。

## 考え方

a の大きさで分けます。

## 小さい例で確認

入力
```text
3200
pink
```

出力
```text
pink
```

ちょうど 3200 も「以上」です。

## コード

```python
a = int(input())
s = input()
print(s if a >= 3200 else "red")
```

計算量：O(1)

## 間違えやすいところ

- s は変数なので `"` をつけず、red は文字なので `"` をつけます。

## 覚えておきたいこと

変数と文字列を区別する。
