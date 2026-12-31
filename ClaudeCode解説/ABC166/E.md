# ABC166 E - This Message Will Self-Destruct in 5s

[問題ページ](https://atcoder.jp/contests/abc166/tasks/abc166_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：式を左右に分ける**

## 問題の要約

`番号の差 = 身長の和` となる2人組は何組ありますか。

- N ≤ 2×10^5

## 考え方

i < j とすると、条件は `j − i = A_i + A_j` です。i と j を左右に分けると、

```
i + A_i = j − A_j
```

だから、左から順に見ていき、「今までの `i + A_i`」の個数を辞書に入れておきます。j を見るとき、`j − A_j` が何個あったかを足せば答えです。

## 小さい例で確認

入力
```text
4
1 1 1 1
```

出力
```text
2
```

差が 2 の組で、(1,3) と (2,4) です。

## コード

```python
from collections import defaultdict

N = int(input())
A = list(map(int, input().split()))
count = defaultdict(int)  # i + A_i の個数
ans = 0
for j, a in enumerate(A, start=1):
    ans += count[j - a]
    count[j + a] += 1
print(ans)
```

計算量：O(N)

## 間違えやすいところ

- 全部の組を調べると、約200億回になります。

## 覚えておきたいこと

2つの番号の式は、**i だけの式 = j だけの式**に変形する。
