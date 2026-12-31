# ABC344 D - String Bags

[問題ページ](https://atcoder.jp/contests/abc344/tasks/abc344_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：袋ごとに、T の何文字目まで作れたか**

## 問題の要約

袋 1〜N を順に見て、それぞれの袋から、1円で文字列を1つ選んで S の後ろにつなげる（または何もしない）ことができます。S を T と同じにするための、最小の金額を求めてください（できなければ −1）。

- |T| ≤ 100、N ≤ 100

## 考え方

作っている途中の S は、いつも T の先頭の部分でなければなりません。だから、状態は「**T の何文字目まで作れたか**」だけです。

`dp[i]` = T の先頭 i 文字を作るための最小の金額とします。袋の文字列 s について、`T の i 文字目から s と一致する` なら、

```
new[i + len(s)] = min( …, dp[i] + 1 )
```

です。何もしないときは、dp をそのまま引きつぎます。

1つの袋からは1つしか選べないので、袋ごとに、元の dp から新しい dp を作ります。

## 小さい例で確認

入力
```text
abcde
3
3 ab abc abcd
4 f c cd bcde
2 e de
```

出力
```text
2
```

abc と de で作れます。

## コード

```python
T = input()
N = int(input())
INF = 10**9
dp = [INF] * (len(T) + 1)
dp[0] = 0
for _ in range(N):
    words = input().split()[1:]
    new = dp[:]
    for s in words:
        for i in range(len(T)):
            if dp[i] < INF and T.startswith(s, i):
                j = i + len(s)
                new[j] = min(new[j], dp[i] + 1)
    dp = new
print(dp[len(T)] if dp[len(T)] < INF else -1)
```

計算量：O(N × A × |T| × 文字列の長さ)

## 間違えやすいところ

- dp を直接書きかえると、同じ袋から2つ選んでしまうことがあります。

## 覚えておきたいこと

文字列を先頭から作る問題は、**「何文字目まで作れたか」を番号**にした DP。
