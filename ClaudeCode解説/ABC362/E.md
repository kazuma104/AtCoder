# ABC362 E - Count Arithmetic Subsequences

[問題ページ](https://atcoder.jp/contests/abc362/tasks/abc362_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最後の要素と差と長さで数える**

## 問題の要約

数列 A の部分列（場所が違えば別のもの）のうち、長さ k の等差数列は何個ありますか。k = 1〜N について求めてください（mod 998244353）。

- N ≤ 80

## 考え方

等差数列は、「最後の要素」と「差 d」が決まれば、次に続けられる値が決まります。そこで、

`count[j][d][k]` = 最後が j 番目で、差が d、長さが k（2以上）の個数

とします。j の1つ前の要素を i とすると、`d = A_j − A_i` に決まります。

- 長さ 2：(i, j) だけの1個
- 長さ k + 1：`count[i][d][k]` 個

差 d は、辞書で持ちます。(i, j) の組は N²/2 個、それぞれ長さが N 通りなので、とても軽い計算です。

長さ 1 は N 個です。

## 小さい例で確認

入力
```text
5
1 2 3 2 3
```

出力
```text
5 10 3 0 0
```

長さ3は、1 2 3（2通り…最後の3が2つ）と 1 2 3（2番目の2）で3個です。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
MOD = 998244353
ans = [0] * (N + 1)
ans[1] = N
count = [{} for _ in range(N)]  # count[j][d][k]
for j in range(N):
    for i in range(j):
        d = A[j] - A[i]
        now = count[j].setdefault(d, [0] * (N + 1))
        now[2] += 1
        if d in count[i]:
            before = count[i][d]
            for k in range(2, N):
                now[k + 1] += before[k]
    for lengths in count[j].values():
        for k in range(2, N + 1):
            ans[k] += lengths[k]
print(*[x % MOD for x in ans[1:]])
```

計算量：O(N³)

## 間違えやすいところ

- 長さ 2 の部分列は、いつも等差数列です。

## 覚えておきたいこと

等差数列の DP は、**「最後の要素」と「差」**を状態にする。
