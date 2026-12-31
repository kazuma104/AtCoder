# ABC229 G - Longest Y

[問題ページ](https://atcoder.jp/contests/abc229/tasks/abc229_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：番号を引いて、真ん中に集める**

## 問題の要約

Y と . の文字列で、隣り合う文字の入れ替えを K 回まで行えます。Y を最大で何個続けられますか。

- |S| ≤ 2×10^5、K ≤ 10^12

## 考え方

### 集める Y を選ぶ

続けて並べる Y は、もとの列でも続いた番号の Y（l 番目〜 r 番目の Y）を選ぶのが最善です。

### 必要な回数

i 番目の Y の場所を p_i とします。続けて並べると、場所は `s+l, s+l+1, …` のように1ずつ増えます。そこで、`q_i = p_i − i` とすると、「**全部の q を同じ値にそろえる**」問題になります。

1点に集める距離の合計は、**真ん中（中央値）**に集めるときに最小です。q は小さい順に並んでいるので、中央値は真ん中の番号の q です。合計は、累積和ですぐに計算できます。

### 尺取り法

左端 l を増やすと、右端 r も減ることはないので、2つの端を順に動かせば O(N) で一番長い区間が見つかります。

## 小さい例で確認

入力
```text
Y.Y..Y
2
```

出力
```text
2
```

2つは1回で続けられますが、3つ続けるには3回必要です。

## コード

```python
S = input()
K = int(input())
q = []
for i, c in enumerate(S):
    if c == "Y":
        q.append(i - len(q))
total = [0]
for x in q:
    total.append(total[-1] + x)


def cost(l, r):
    # 番号 l 〜 r-1 の Y を続けるための回数
    m = (l + r) // 2
    left = q[m] * (m - l) - (total[m] - total[l])
    right = (total[r] - total[m]) - q[m] * (r - m)
    return left + right


best = 0
r = 0
for l in range(len(q)):
    r = max(r, l + 1)
    while r < len(q) and cost(l, r + 1) <= K:
        r += 1
    best = max(best, r - l)
print(best)
```

計算量：O(|S|)

## 間違えやすいところ

- Y が1つもないときの答えは 0 です。

## 覚えておきたいこと

「隣同士の入れ替えで集める」は、**場所から番号を引き、中央値に集める**。
