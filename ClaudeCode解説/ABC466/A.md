# ABC466 A - Compromise

[問題ページ](https://atcoder.jp/contests/abc466/tasks/abc466_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部マイナスか**

## 問題の要約

N 個の選択肢の嬉しさ X_i が、全部マイナスなら `Yes`、違えば `No` を出力してください。

## 考え方

一番大きいものがマイナスなら、全部マイナスです。

## 小さい例で確認

入力
```text
3
-5 0 -2
```

出力
```text
No
```

0 はマイナスではありません。

## コード

```python
N = int(input())
print("Yes" if max(map(int, input().split())) < 0 else "No")
```

計算量：O(N)

## 間違えやすいところ

- 0 を含めないように、`<` を使います。

## 覚えておきたいこと

全部が 0 より小さい ＝ **最大が 0 より小さい**。
