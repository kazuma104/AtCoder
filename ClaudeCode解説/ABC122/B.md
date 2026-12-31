# ABC122 B - ATCoder

[問題ページ](https://atcoder.jp/contests/abc122/tasks/abc122_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：部分文字列を全部調べる**

## 問題の要約

文字列 S から、続いた部分を取り出します。A, C, G, T だけでできているもののうち、最大の長さを求めてください（なければ 0）。

- |S| ≤ 10

## 考え方

左から順に見て、ACGT の文字が今いくつ続いているかを数えます。違う文字が来たら 0 にもどします。途中の最大が答えです。

## 小さい例で確認

入力
```text
ATCODER
```

出力
```text
3
```

`ATC` です。

## コード

```python
best = 0
now = 0
for c in input():
    if c in "ACGT":
        now += 1
        best = max(best, now)
    else:
        now = 0
print(best)
```

計算量：O(|S|)

## 間違えやすいところ

- 合計の個数ではなく、続いている長さです。

## 覚えておきたいこと

「続いている長さ」は、**増やすか、0 にもどす**。
