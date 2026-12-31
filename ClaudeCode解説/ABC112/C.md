# ABC112 C - Pyramid

[問題ページ](https://atcoder.jp/contests/abc112/tasks/abc112_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全探索**

## 問題の要約

ピラミッドの中心 (Cx, Cy) と高さ H を求めてください。座標 (X, Y) の高度は `max(H − |X−Cx| − |Y−Cy|, 0)` です。N 個の地点の高度が分かっています。

- 0 ≤ Cx, Cy ≤ 100

## 考え方

中心の候補は 101×101 = 約1万通りなので、全部試します。

中心を決めると、**高度が 1 以上の情報**を1つ使って、H が計算できます。

```
H = h + |x − Cx| + |y − Cy|
```

この H で、全部の情報が正しいかを確認します。

高度 0 の情報からは「H がこれ以下」としか分からないので、H を求めるのには使えません。

## 小さい例で確認

入力
```text
5
5 5 3
6 5 2
4 5 2
5 6 2
5 4 2
```

出力
```text
5 5 3
```

中心が (5,5) なら H = 3 で、残りの4つも 3−1 = 2 と一致します。

## コード

```python
N = int(input())
info = [tuple(map(int, input().split())) for _ in range(N)]
info.sort(key=lambda t: -t[2])  # 高度の高い情報を先頭にする


def solve():
    x0, y0, h0 = info[0]
    for cx in range(101):
        for cy in range(101):
            H = h0 + abs(x0 - cx) + abs(y0 - cy)
            if all(max(H - abs(x - cx) - abs(y - cy), 0) == h for x, y, h in info):
                return cx, cy, H


print(*solve())
```

計算量：O(101² × N)

## 間違えやすいところ

- 最初の情報の高度が 0 のとき、それで H を計算すると間違えます。

## 覚えておきたいこと

候補が少なければ全部試す。残りの値は**情報から計算**する。
