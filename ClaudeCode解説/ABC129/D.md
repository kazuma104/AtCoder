# ABC129 D - Lamp

[問題ページ](https://atcoder.jp/contests/abc129/tasks/abc129_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：4方向の累積**

## 問題の要約

障害物のあるマス目に明かりを1つ置くと、上下左右に、障害物の手前まで照らします。照らせるマスの最大数を求めてください。

- H, W ≤ 2000

## 考え方

マスごとに4方向を調べると、最悪で400万 × 4000 回になり、間に合いません。

方向ごとに「自分を含めて、何マス続いているか」を先に計算します。たとえば左方向なら、

```
left[i][j] = 障害物なら 0、そうでなければ left[i][j−1] + 1
```

4方向を求めたら、合計から 3 を引きます（自分のマスを4回数えているため）。

マスが400万個あるので、numpy で1行（1列）ずつまとめて計算します。

## 小さい例で確認

入力
```text
2 3
..#
.#.
```

出力
```text
3
```

左上に置くと、右に1つ、下に1つと自分で、3マスです。

## コード

```python
import numpy as np

H, W = map(int, input().split())
free = np.array([[c == "." for c in input()] for _ in range(H)], dtype=np.int32)


def from_top(a):
    # 上に向かって何マス続いているか
    result = a.copy()
    for i in range(1, len(a)):
        result[i] = (result[i - 1] + 1) * a[i]
    return result


up = from_top(free)
down = from_top(free[::-1])[::-1]  # 上下を逆にして計算し、戻す
left = from_top(free.T).T  # 縦と横を入れ替える
right = from_top(free.T[::-1])[::-1].T
print(int((up + down + left + right).max()) - 3)
```

計算量：O(HW)

## 間違えやすいところ

- 自分のマスを4回数えているので、3 を引きます。

## 覚えておきたいこと

「続いている長さ」は、**隣の結果 + 1** で全部求められる。
