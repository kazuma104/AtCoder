# ABC432 D - Suddenly, A Tempest

[問題ページ](https://atcoder.jp/contests/abc432/tasks/abc432_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：長方形を切り分けて動かす**

## 問題の要約

最初、X×Y の長方形が黒く塗られています。N 回、「x = A を境に、左側は下へ B、右側は上へ B ずらす」か、その x と y を入れかえた操作をします。最後の黒いマスの連結成分の個数と、それぞれの大きさを求めてください。

- N ≤ 14、座標は 10^8 くらいまで

## 考え方

### 長方形の一覧で持つ

マスは多すぎるので、黒い部分を**長方形の一覧**で持ちます。1回の操作で、境目をまたぐ長方形は2つに切れ、それぞれが動きます。1つの長方形は、多くても2つになるだけなので、最後の長方形は `2^14 = 16384` 個以下です。

### つながりを調べる

2つの長方形がつながるのは、「片方の右はしの隣が、もう片方の左はし」で、縦の範囲が重なっているとき（または、縦と横を入れかえた場合）です。

全部の組を調べると約1億組で、少し重いです。そこで、「右はしの隣の座標」ごとに、左側の長方形と右側の長方形を集め、それぞれを縦の座標の順に並べて、**尺取り法**で重なる組だけを見つけます。黒い長方形同士は重ならないので、同じ組の中では、縦の範囲は離れています。

つながった長方形は **Union-Find** でまとめ、面積を足します。

## 小さい例で確認

入力
```text
2 3 4
X 1 2
Y 1 2
```

出力
```text
3
1 3 8
```

1 回目で縦 1 列（4 マス）と 2 列（8 マス）に分かれ、2 回目で 1 列の方が 3 マスと 1 マスに分かれます。

## コード

```python
import sys


def main():
    N, X, Y = map(int, input().split())
    rects = [(0, X - 1, 0, Y - 1)]  # (左, 右, 下, 上)
    for _ in range(N):
        c, a, b = input().split()
        a, b = int(a), int(b)
        new = []
        for x1, x2, y1, y2 in rects:
            if c == "X":
                if x1 < a:
                    new.append((x1, min(x2, a - 1), y1 - b, y2 - b))
                if x2 >= a:
                    new.append((max(x1, a), x2, y1 + b, y2 + b))
            else:
                if y1 < a:
                    new.append((x1 - b, x2 - b, y1, min(y2, a - 1)))
                if y2 >= a:
                    new.append((x1 + b, x2 + b, max(y1, a), y2))
        rects = new
    n = len(rects)
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for turn in range(2):
        left, right = {}, {}  # 境目の座標 -> そこで終わる / 始まる長方形
        for i, (x1, x2, y1, y2) in enumerate(rects):
            if turn == 1:
                x1, x2, y1, y2 = y1, y2, x1, x2
            left.setdefault(x2 + 1, []).append((y1, y2, i))
            right.setdefault(x1, []).append((y1, y2, i))
        for x, P in left.items():
            if x not in right:
                continue
            P.sort()
            R = sorted(right[x])
            i = j = 0
            while i < len(P) and j < len(R):
                if max(P[i][0], R[j][0]) <= min(P[i][1], R[j][1]):
                    parent[find(P[i][2])] = find(R[j][2])
                if P[i][1] < R[j][1]:  # 先に終わる方を進める
                    i += 1
                else:
                    j += 1
    area = {}
    for i, (x1, x2, y1, y2) in enumerate(rects):
        r = find(i)
        area[r] = area.get(r, 0) + (x2 - x1 + 1) * (y2 - y1 + 1)
    print(len(area))
    print(*sorted(area.values()))


main()
```

計算量：O(2^N N)

## 間違えやすいところ

- 角だけで触れている長方形は、つながっていません。

## 覚えておきたいこと

とても広いマス目は、**長方形の一覧**で持つ。切る操作が少なければ、個数は `2^回数` まで。
