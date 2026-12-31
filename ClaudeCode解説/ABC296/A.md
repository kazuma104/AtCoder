# ABC296 A - Alternately

[問題ページ](https://atcoder.jp/contests/abc296/tasks/abc296_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：となり同士が違うか**

## 問題の要約

`M` と `F` の列で、となり同士がいつも違うなら `Yes`、違わないところがあれば `No` を出力してください。

## 考え方

交互でないなら、`MM` か `FF` がどこかにあります。それがないかを調べます。

## 小さい例で確認

入力
```text
6
MFMFMF
```

出力
```text
Yes
```

交互です。

## コード

```python
N = int(input())
S = input()
print("No" if "MM" in S or "FF" in S else "Yes")
```

計算量：O(N)

## 間違えやすいところ

- 1 人だけのときも、交互に並んでいると考えます。

## 覚えておきたいこと

となり同士の条件は、**2 文字の形を探す**。
