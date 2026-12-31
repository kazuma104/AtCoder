# ABC219 F - Cleaning Robot

[問題ページ](https://atcoder.jp/contests/abc219/tasks/abc219_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ずれが同じものをまとめる**

## 問題の要約

L, R, U, D の文字列 S を K 回繰り返して、ロボットが動きます。1回でも通ったマスの数を求めてください。

- |S| ≤ 2×10^5、K ≤ 10^12

## 考え方

### 1回分のずれ

S を1回実行すると、いつも同じだけ (a, b) ずれます。だから、1回目に通った点 (x, y) は、2回目以降、(x+a, y+b), (x+2a, y+2b), … と K 個の点になります。

### 同じ列に並ぶ点をまとめる

点ごとの列は、重なることがあります。a > 0 になるように（必要なら左右を反転、または x と y を入れ替え）しておくと、点 (x, y) は

- `q = x ÷ a`（切り捨て）だけ戻した点 `(x − qa, y − qb)` で代表できる

代表の点が同じものは、同じ列の上にいます。違いは番号 q だけです。

1つの列の中では、「q から K 個分」の区間がいくつか重なっています。q を小さい順に並べて、

- 次の q までの差が K 以下 → 差の分だけ新しいマス
- 最後の q → K 個

を足せば、重なりなしで数えられます。

### 最初のマス

(0, 0) だけは「動く前」のマスなので、ほかと同じ区間に入っているかを別に確認します。

(a, b) = (0, 0) のときは、1回目のマスだけを数えます。

## 小さい例で確認

入力
```text
RD
2
```

出力
```text
5
```

(0,0) → (1,0) → (1,1) → (2,1) → (2,2) の5マスです。

## コード

```python
S = input()
K = int(input())
step = {"L": (-1, 0), "R": (1, 0), "U": (0, -1), "D": (0, 1)}
x = y = 0
points = set()
for c in S:
    x += step[c][0]
    y += step[c][1]
    points.add((x, y))
a, b = x, y

if a == b == 0:
    points.add((0, 0))
    print(len(points))
else:
    if a == 0:  # x と y を入れ替える
        a, b = b, a
        points = {(y, x) for x, y in points}
    if a < 0:  # 左右を反転する
        a = -a
        points = {(-x, y) for x, y in points}
    lines = {}
    for x, y in points:
        q = x // a
        lines.setdefault((x - q * a, y - q * b), []).append(q)

    ans = 0
    for qs in lines.values():
        qs.sort()
        ans += K  # 最後の点の分
        for p, q in zip(qs, qs[1:]):
            ans += min(K, q - p)
    # 最初のマス (0, 0) が、もう数えられているか
    if not any(q <= 0 < q + K for q in lines.get((0, 0), [])):
        ans += 1
    print(ans)
```

計算量：O(|S| log |S|)

## 間違えやすいところ

- 切り捨ての割り算は、マイナスの数でも正しく「下に」切り捨てる必要があります（Python の `//` はそうなります）。

## 覚えておきたいこと

同じ動きの繰り返しは、**1回分のずれで割った余り**が同じ点をまとめる。
