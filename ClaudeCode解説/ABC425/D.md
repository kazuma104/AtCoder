# ABC425 D - Ulam-Warburton Automaton

[問題ページ](https://atcoder.jp/contests/abc425/tasks/abc425_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：新しく黒くなったマスの隣だけを見る**

## 問題の要約

H×W のマス目で、「黒いマスとちょうど1つだけ隣り合う白いマスを、全部同時に黒くする」ことを、とても多くの回数くり返します。最後の黒いマスの個数を求めてください。

- H×W ≤ 3×10^5

## 考え方

毎回、全部のマスを調べると時間がかかります。

白いマスが新しく「ちょうど1つと隣り合う」ようになるのは、隣が**前の回に黒くなった**ときだけです。だから、前の回に黒くなったマスの隣だけを調べればよいです（幅優先探索と同じ）。

マスごとに「隣の黒いマスの数」を持ちます。

1. 前の回に黒くなったマスの、隣の白いマスの数を 1 増やす。それらを候補にする
2. 数を増やし終わってから、候補のうち、数がちょうど 1 のマスを、同時に黒くする

一度 2 以上になったマスは、二度と 1 にならないので、黒くなりません。

## 小さい例で確認

入力
```text
3 5
.....
..#..
.....
```

出力
```text
11
```

1 回目で上下左右の 4 マス、その後、外側へのびます。

## コード

```python
import sys


def main():
    H, W = map(int, input().split())
    w = W + 2
    grid = "#" * w + "".join("#" + input() + "#" for _ in range(H)) + "#" * w
    size = len(grid)
    # まわりの壁は「黒」にして、塗られないようにする（最後に数えない）
    black = [c == "#" for c in grid]
    count = [0] * size
    now = []
    for i in range(1, H + 1):
        for v in range(i * w + 1, i * w + 1 + W):
            if black[v]:
                now.append(v)
    ans = 0
    while now:
        ans += len(now)
        check = []
        for v in now:
            for u in (v - 1, v + 1, v - w, v + w):
                if not black[u]:
                    count[u] += 1
                    check.append(u)
        now = []
        for u in check:
            if count[u] == 1:
                black[u] = True
                now.append(u)
    print(ans)


main()
```

計算量：O(HW)

## 間違えやすいところ

- 数えながらすぐに黒くすると、「同時に」になりません。

## 覚えておきたいこと

広がっていく操作は、**前の回に変わった所の隣だけ**を見る。
