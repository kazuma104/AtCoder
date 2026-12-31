# ABC080 B - Harshad Number

[問題ページ](https://atcoder.jp/contests/abc080/tasks/abc080_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：桁の和で割る**

## 問題の要約

整数 N が、各桁の数字の和で割り切れるなら `Yes`、割り切れないなら `No` を出力してください。

## 考え方

文字列のまま読むと、1 桁ずつ足すのが簡単です。`sum(map(int, N))` で桁の和が求まります。その後、N を整数に直して割ります。

## 小さい例で確認

入力
```text
12
```

出力
```text
Yes
```

1 + 2 = 3 で、12 は 3 で割り切れます。

## コード

```python
N = input()
print("Yes" if int(N) % sum(map(int, N)) == 0 else "No")
```

計算量：O(桁数)

## 間違えやすいところ

- 割られるのは N、割るのは桁の和です。

## 覚えておきたいこと

桁の和は `sum(map(int, 文字列))`。
