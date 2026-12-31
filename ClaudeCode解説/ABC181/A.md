# ABC181 A - Heavy Rotation

[問題ページ](https://atcoder.jp/contests/abc181/tasks/abc181_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：偶数か奇数か**

## 問題の要約

今日は白い服で、毎日、白と黒を交互に着ます。N 日後が白なら `White`、黒なら `Black` を出力してください。

## 考え方

N が偶数なら今日と同じ白、奇数なら黒です。

## 小さい例で確認

入力
```text
2
```

出力
```text
White
```

白 → 黒 → 白 です。

## コード

```python
print("White" if int(input()) % 2 == 0 else "Black")
```

計算量：O(1)

## 間違えやすいところ

- 0 日後（今日）が白です。

## 覚えておきたいこと

交互にくり返すものは、**偶数・奇数**で決まる。
