# ABC147 F - Sum Difference

[問題ページ](https://atcoder.jp/contests/abc147/tasks/abc147_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：区間の和集合**

## 問題の要約

初項 X、公差 D、長さ N の数列から、いくつか選んで合計を S、残りの合計を T とします。S − T は何通りありますか。

- N ≤ 2×10^5、|X|, |D| ≤ 10^8

## 考え方

S + T は一定なので、**S が何通りあるか**を数えれば同じです。

### k 個選ぶとき

k 個選んだ合計は、`k × X + D × m` です。m は「選んだ番号（0〜N−1）の合計」で、最小 `0+1+...+(k−1)` から最大まで、**全部の整数**をとれます。

### 重なりを数える

違う k でも、同じ合計になることがあります。`k × X` を D で割った商を q、余りを r とすると、

```
合計 = r + D × (q + m)
```

なので、**r が同じ k 同士**で、`q + m` の範囲（区間）が重なる可能性があります。r ごとに区間を集め、全部を合わせた長さを数えます。左端の順に並べて、右端を延ばしながら足していきます。

### 特別な場合

- D = 0：合計は `k × X`。X = 0 なら 1 通り、そうでなければ N+1 通り
- D < 0：X と D の符号を両方変えても、種類の数は変わりません

## 小さい例で確認

入力
```text
3 4 2
```

出力
```text
8
```

数列は 4, 6, 8。S は 0, 4, 6, 8, 10, 12, 14, 18 の8通りです。

## コード

```python
from collections import defaultdict

N, X, D = map(int, input().split())

if D == 0:
    print(1 if X == 0 else N + 1)
else:
    if D < 0:
        X, D = -X, -D
    groups = defaultdict(list)  # 余り → 区間のリスト
    for k in range(N + 1):
        q, r = divmod(k * X, D)
        smallest = k * (k - 1) // 2
        largest = k * (2 * N - k - 1) // 2
        groups[r].append((q + smallest, q + largest))

    ans = 0
    for sections in groups.values():
        sections.sort()
        end = -10**20  # 今まで数えた右端
        for l, r in sections:
            if r > end:
                ans += r - max(l, end + 1) + 1
                end = r
    print(ans)
```

計算量：O(N log N)

## 間違えやすいところ

- X がマイナスのとき、Python の `divmod` は余りを必ず 0 以上にするので、そのまま使えます。

## 覚えておきたいこと

重なりのある範囲は、**区間にして和集合の長さ**を数える。
