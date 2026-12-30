# ABC164 D - Multiple of 2019

[問題ページ](https://atcoder.jp/contests/abc164/tasks/abc164_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：後ろからの余り**

## 問題の要約

1〜9 の数字の文字列 S の、連続する部分で、2019 の倍数になるものは何個ありますか。

- |S| ≤ 2×10^5

## 考え方

i 文字目から最後までを数と見たものを `T_i` とします。i 文字目から j 文字目までの数 x は、

```
x × 10^(後ろの桁数) = T_i − T_{j+1}
```

2019 = 3 × 673 は 10 の約数（2 と 5）を含まないので、x が 2019 の倍数であることは、「**T_i と T_{j+1} の余りが同じ**」と同じ意味です。

後ろから余りを計算し、同じ余りが何回出たかを数えながら足します。

## 小さい例で確認

入力
```text
121148
```

出力
```text
1
```

12114 = 2019 × 6 の1個です。

## コード

```python
S = input()
MOD = 2019
count = [0] * MOD
count[0] = 1  # 何もない部分
ans = 0
remainder = 0
ten = 1
for c in reversed(S):
    remainder = (remainder + int(c) * ten) % MOD
    ten = ten * 10 % MOD
    ans += count[remainder]
    count[remainder] += 1
print(ans)
```

計算量：O(|S|)

## 間違えやすいところ

- 最初の `count[0] = 1` を忘れると、最後の文字で終わる部分を数え落とします。

## 覚えておきたいこと

部分文字列の倍数は、**余りが同じ2つの位置**を探す。
