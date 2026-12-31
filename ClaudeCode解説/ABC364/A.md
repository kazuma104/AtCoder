# ABC364 A - Glutton Takahashi

[問題ページ](https://atcoder.jp/contests/abc364/tasks/abc364_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：甘いものが続くか**

## 問題の要約

N 個の料理を順に食べます。`sweet` を 2 つ続けて食べると、その後は食べられません。全部食べられるなら `Yes`、違えば `No` を出力してください。

## 考え方

続いたところが**一番最後**なら、その後に料理がないので、全部食べ終わっています。だから、最後の 1 つを除いた列の中に、`sweet` が 2 つ続くところがあるかを調べます。

## 小さい例で確認

入力
```text
5
salty
sweet
salty
salty
sweet
```

出力
```text
Yes
```

続くところはありません。

## コード

```python
N = int(input())
S = [input() for _ in range(N)]
bad = any(S[i] == S[i + 1] == "sweet" for i in range(N - 2))
print("No" if bad else "Yes")
```

計算量：O(N)

## 間違えやすいところ

- 最後の 2 つが両方 `sweet` でも `Yes` です。

## 覚えておきたいこと

**最後の場合**が特別でないか確かめる。
