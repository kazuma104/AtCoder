# ABC400 D - Takahashi the Wall Breaker

[問題ページ](https://atcoder.jp/contests/abc400/tasks/abc400_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：歩くのは 0、前蹴りは 1 の最短経路**

## 問題の要約

H×W のマスに道と壁があります。隣の道へは自由に動けます。「前蹴り」をすると、ある方向の1つ先と2つ先の壁が道になります。出発点から目的地まで行くための、前蹴りの最小の回数を求めてください。

- H, W ≤ 1000

## 考え方

前蹴りを1回すると、その方向の1つ先と2つ先のマスへ行けるようになります。だから、マスの間の移動を、

- 隣の道へ：コスト 0
- 上下左右の1つ先か2つ先（壁でもよい）へ：コスト 1

と考えます。コストが 0 と 1 だけなので、**回数ごとに広げる幅優先探索**ができます。

1. 今の回数で行けるマスから、コスト 0 で行けるマスを全部加える
2. それらから、コスト 1 で行ける、まだのマスを集めて、次の回数とする

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5 4
.#..
#.#.
##.#
#.##
.#..
1 1 5 4
```

出力
```text
2
```

途中の壁を、2回の前蹴りでこわして進みます。

## コード

```python
def main():
    H, W = map(int, input().split())
    w = W + 4  # まわりを 2 マスずつ広げておく
    S = [""] * H
    for i in range(H):
        S[i] = input()
    size = (H + 4) * w
    road = [False] * size
    seen = [True] * size  # まわりは、行けないので「見た」ことにする
    for i in range(H):
        for j in range(W):
            v = (i + 2) * w + j + 2
            road[v] = S[i][j] == "."
            seen[v] = False
    a, b, c, d = map(int, input().split())
    start, goal = (a + 1) * w + b + 1, (c + 1) * w + d + 1
    seen[start] = True
    now = [start]
    kicks = 0
    while True:
        for v in now:  # コスト 0 で行ける所を、後ろに加えていく
            for u in (v - 1, v + 1, v - w, v + w):
                if road[u] and not seen[u]:
                    seen[u] = True
                    now.append(u)
        if seen[goal]:
            print(kicks)
            return
        after = []
        for v in now:
            for u in (v - 1, v + 1, v - w, v + w, v - 2, v + 2, v - 2 * w, v + 2 * w):
                if not seen[u]:
                    seen[u] = True
                    after.append(u)
        now = after
        kicks += 1


main()
```

計算量：O(HW)

## 間違えやすいところ

- 1回の前蹴りで、2マス分の壁をこえられます。

## 覚えておきたいこと

コストが 0 と 1 だけの最短経路は、**0 で行ける所を先に全部広げる**。
