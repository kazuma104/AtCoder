# ABC346 B - Piano

[問題ページ](https://atcoder.jp/contests/abc346/tasks/abc346_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：始まりの場所は 12 通り**

## 問題の要約

`wbwbwwbwbwbw` を無限にくり返した文字列の中に、`w` が W 個、`b` が B 個の続いた部分があるなら `Yes`、ないなら `No` を出力してください。

- W, B ≤ 100

## 考え方

部分の長さは `W + B` に決まっています。くり返しの長さは 12 なので、始まりの場所は 12 通りだけ試せば十分です。それぞれで `w` の個数が W かを調べます。

## 小さい例で確認

入力
```text
3 2
```

出力
```text
Yes
```

`bwwbw` などがあります。

## コード

```python
W, B = map(int, input().split())
S = "wbwbwwbwbwbw" * 20
n = W + B
print("Yes" if any(S[i:i + n].count("w") == W for i in range(12)) else "No")
```

計算量：O(12 × (W + B))

## 間違えやすいところ

- くり返しの回数が少ないと、長い部分が途中で切れてしまいます。200 + 12 文字以上が必要です。

## 覚えておきたいこと

くり返しの文字列では、**始まりは 1 周期分だけ試す**。
