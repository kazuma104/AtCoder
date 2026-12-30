# ABC421 D - RLE Moving

[問題ページ](https://atcoder.jp/contests/abc421/tasks/abc421_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：相手から見た位置と速さで考える**

## 問題の要約

2人が無限に広いマス目を動きます。動き方は「文字 S'_i を A_i 回」の形で与えられます。N 回の移動の中で、移動した直後に2人が同じマスにいた回数を求めてください。

- N ≤ 10^14、M, L ≤ 10^5

## 考え方

2人のどちらかの向きが変わる時刻で区切ると、区間は `M + L` 個以下です。1つの区間の中では、2人ともまっすぐ動きます。

**高橋くんから見た青木くんの位置** (r, c) を考えると、1回ごとに、決まった量 (dr, dc) ずつ変わります。k 回目（1 ≤ k ≤ 区間の長さ）の後に同じマスになるのは、

```
r + k × dr = 0  かつ  c + k × dc = 0
```

のときです。

- (dr, dc) = (0, 0)：もともと同じマスなら、区間の長さの全部の回数。違えば 0 回
- そうでなければ：k は多くても1つ。dr（または dc）が 0 でない方から k を求め、もう片方も合うか確かめる

## 小さい例で確認

入力
```text
0 0 4 2
3 2 1
R 2
D 1
U 3
```

出力
```text
1
```

3 回目の後に (1, 2) で会います。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    r = int(data[2]) - int(data[0])
    c = int(data[3]) - int(data[1])
    M, L = int(data[5]), int(data[6])
    move = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
    S = [(move[data[i]], int(data[i + 1])) for i in range(7, 7 + 2 * M, 2)]
    T = [(move[data[i]], int(data[i + 1])) for i in range(7 + 2 * M, 7 + 2 * (M + L), 2)]
    ans = 0
    i = j = 0
    a, b = S[0][1], T[0][1]  # 今のかたまりの残り
    while True:
        n = min(a, b)
        (x, y), (u, v) = S[i][0], T[j][0]
        dr, dc = u - x, v - y
        if dr == 0 and dc == 0:
            if r == 0 and c == 0:
                ans += n
        else:
            k = -r // dr if dr else -c // dc
            if 1 <= k <= n and r + k * dr == 0 and c + k * dc == 0:
                ans += 1
        r += n * dr
        c += n * dc
        a -= n
        b -= n
        if a == 0:
            i += 1
            if i == M:
                break
            a = S[i][1]
        if b == 0:
            j += 1
            b = T[j][1]
    print(ans)


main()
```

計算量：O(M + L)

## 間違えやすいところ

- 最初の位置が同じでも、移動する前なので数えません。
- すれ違うだけ（k が整数にならない）のときは、数えません。

## 覚えておきたいこと

2つの物が動く問題は、**片方から見た、もう片方の動き**にする。
