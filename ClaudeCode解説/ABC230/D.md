# ABC230 D - Destroyer Takahashi

[問題ページ](https://atcoder.jp/contests/abc230/tasks/abc230_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：右端の順にパンチする**

## 問題の要約

N 枚の壁があり、壁 i は L_i 〜 R_i 列目にあります。1回のパンチで、続いた D 列にかかる壁を全部壊せます。最小の回数を求めてください。

- N ≤ 2×10^5

## 考え方

壁を**右端 R の小さい順**に見ます。

まだ壊れていない壁の中で、右端が一番左にある壁を考えます。この壁は必ず壊さなければなりません。パンチの**左端をちょうどその壁の右端 R** に合わせるのが、一番右まで届くので最善です。

パンチが届くのは R + D − 1 列目までです。次の壁の L がこれ以下なら、もう壊れています（右端は R 以上なので）。

## 小さい例で確認

入力
```text
3 3
1 2
5 9
4 7
```

出力
```text
2
```

2〜4列目で1番目と3番目、9〜11列目で2番目を壊します。

## コード

```python
import sys
input = sys.stdin.readline

N, D = map(int, input().split())
walls = []
for _ in range(N):
    l, r = map(int, input().split())
    walls.append((r, l))
walls.sort()

count = 0
reach = 0  # 最後のパンチが届いた列
for r, l in walls:
    if l > reach:
        count += 1
        reach = r + D - 1
print(count)
```

計算量：O(N log N)

## 間違えやすいところ

- 左端の順に見ると、どこでパンチするかを決めにくくなります。

## 覚えておきたいこと

「全部の区間に触れる」最小回数は、**右端の順**に、右端ぎりぎりで打つ。
