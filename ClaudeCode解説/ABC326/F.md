# ABC326 F - Robot Rotation

[問題ページ](https://atcoder.jp/contests/abc326/tasks/abc326_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：縦と横に分けて、それぞれ半分全列挙**

## 問題の要約

ロボットが原点で右を向いています。N 回、「右か左に90度回って、A_i 進む」ことをします。(X, Y) に着くための回り方を1つ答えてください（なければ No）。

- N ≤ 80

## 考え方

### 縦と横に分ける

毎回90度回るので、1, 3, 5, … 回目は必ず縦に、2, 4, 6, … 回目は必ず横に進みます。しかも、プラスとマイナスのどちらに進むかは、**自由に選べます**。

だから、「40個以下の数にプラスかマイナスを付けて、合計を目標にする」問題を、縦と横で2回解けばよいです。

### 半分全列挙

40個を20個ずつに分けます。前半の合計は `2^20` = 約100万通り、後半も同じです。前半の合計を並べ替えておき、後半の合計 s について、`目標 − s` が前半にあるかを二分探索で調べます。

### 回り方にもどす

進む向きの列が決まったら、前の向きとくらべて、左回りか右回りかを決めます。

## 小さい例で確認

入力
```text
3 -1 1
1 1 1
```

出力
```text
No
```

縦に1と1なので、縦の合計は −2, 0, 2 のどれかです。

## コード

```python
import numpy as np


def signs(values, goal):  # 合計が goal になる符号の列（なければ None）
    half = len(values) // 2
    left, right = values[:half], values[half:]

    def sums(v):  # ビットが 1 ならプラス
        s = np.array([-sum(v)], dtype=np.int64)
        for x in v:
            s = np.concatenate([s, s + 2 * x])
        return s

    a, b = sums(left), sums(right)
    order = np.argsort(a)
    a_sorted = a[order]
    need = goal - b
    place = np.minimum(np.searchsorted(a_sorted, need), len(a) - 1)
    hit = np.flatnonzero(a_sorted[place] == need)
    if len(hit) == 0:
        return None
    t = int(hit[0])
    s = int(order[place[t]])
    result = [s >> i & 1 for i in range(len(left))]
    return result + [t >> i & 1 for i in range(len(right))]


N, X, Y = map(int, input().split())
A = list(map(int, input().split()))
vertical = signs(A[0::2], Y)
horizontal = signs(A[1::2], X)
if vertical is None or horizontal is None:
    print("No")
else:
    # 向き：0 = 右, 1 = 上, 2 = 左, 3 = 下
    now = 0
    ans = ""
    for i in range(N):
        if i % 2 == 0:
            following = 1 if vertical[i // 2] else 3
        else:
            following = 0 if horizontal[i // 2] else 2
        ans += "L" if (following - now) % 4 == 1 else "R"
        now = following
    print("Yes")
    print(ans)
```

計算量：O(2^(N/4) × N)

## 間違えやすいところ

- N = 1 のとき、横に進む回は0回なので、X は 0 でなければなりません。

## 覚えておきたいこと

縦と横が独立なら**別々に**解く。40個の選び方は**半分全列挙**。
