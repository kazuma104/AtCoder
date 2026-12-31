# ABC360 F - InterSections

[問題ページ](https://atcoder.jp/contests/abc360/tasks/abc360_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：l を動かしながら、r ごとの交差の数を持つ**

## 問題の要約

N 個の区間があります。区間 [l, r]（0 ≤ l < r ≤ 10^9、整数）と交差する区間の数を最大にする (l, r) のうち、l が最小、次に r が最小のものを求めてください。

- 交差：2つの区間が、一部だけ重なること（含まれる場合や、端が同じ場合は違う）
- N ≤ 10^5

## 考え方

### 区間 [L, R] と交差する (l, r)

- `L < l < R` で、`r > R`
- `l < L` で、`L < r < R`

のどちらかです。(l, r) を平面の点と見ると、区間1つが、**2つの長方形**になります。一番多くの長方形が重なる点を探す問題です。

### l を小さい順に動かす

r ごとの「今の l での、交差の数」を持ちます。

- 最初（l = 0）は、L ≥ 1 の全部の区間について、`r` が L+1〜R−1 の範囲に 1 を足しておく
- l = L になったら、その範囲から 1 を引く
- l = L + 1 になったら、`r ≥ R + 1` の範囲に 1 を足す
- l = R になったら、それを引く

そのたびに最大値を見て、今までより大きければ、一番左の r を記録します。

### 範囲に足すのを、1点の変更にする

「a 以上に x を足す」は、**差**の列では、a の1か所に x を足すだけです。値は差の累積和なので、セグメント木のそれぞれの区間に、「差の合計」と「累積和の最大」を持たせます。最大になる一番左の場所は、上から下りて探します。

r の候補は、足し始める場所 `L + 1` と `R + 1` だけで十分です。1つも交差しないときの答えは (0, 1) です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5
1 7
3 9
7 18
10 14
15 20
```

出力
```text
4 11
```

公式の例と同じです。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    intervals = list(zip(data[1::2], data[2::2]))
    TOP = 10**9
    points = {1}
    for L, R in intervals:
        points.add(L + 1)
        points.add(R)
        points.add(R + 1)
    points = sorted(points)  # 範囲の始まりと終わりになる r
    number = {x: i for i, x in enumerate(points)}
    size = 1
    while size < len(points):
        size *= 2
    total = [0] * (2 * size)
    INF = 1 << 30
    top = [0] * (2 * size)  # 累積和の最大
    for i in range(size):
        if i >= len(points) or points[i] > TOP:
            top[size + i] = -INF  # 使えない r
    events = []
    for L, R in intervals:
        a, b, c = number[L + 1], number[R], number[R + 1]
        if L >= 1:
            total[size + a] += 1  # l = 0 のとき、r は L+1 から R-1
            total[size + b] -= 1
            events.append((L, a, -1))
            events.append((L, b, 1))
        if L + 1 < R:
            events.append((L + 1, c, 1))
            events.append((R, c, -1))
    for i in range(len(points)):
        if points[i] <= TOP:
            top[size + i] = total[size + i]
    for v in range(size - 1, 0, -1):
        total[v] = total[2 * v] + total[2 * v + 1]
        top[v] = max(top[2 * v], total[2 * v] + top[2 * v + 1])

    def leftmost():
        v = 1
        while v < size:
            v = 2 * v if top[v] == top[2 * v] else 2 * v + 1
        return points[v - size]

    best, ans = 0, (0, 1)
    if top[1] > 0:
        best, ans = top[1], (0, leftmost())
    events.sort()
    for k, (l, i, x) in enumerate(events):
        v = size + i
        total[v] += x
        if top[v] > -INF // 2:
            top[v] += x
        v >>= 1
        while v:
            a, b = top[2 * v], total[2 * v] + top[2 * v + 1]
            total[v] = total[2 * v] + total[2 * v + 1]
            top[v] = a if a > b else b
            v >>= 1
        if k + 1 == len(events) or events[k + 1][0] != l:  # この l の分が終わった
            if top[1] > best:
                best, ans = top[1], (l, leftmost())
    print(*ans)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 端が同じ区間は交差しません。1 を足す範囲を、整数で正しくずらします。

## 覚えておきたいこと

2つの数の組の「重なりの最大」は、**片方を動かしながら、もう片方をセグメント木**で持つ。
