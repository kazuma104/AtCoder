# ABC469 D - The Big Two

[問題ページ](https://atcoder.jp/contests/abc469/tasks/abc469_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最初の決勝の2人のどちらかは、必ず入る**

## 問題の要約

N 人のプレイヤーの M 回の決勝の組 (A_i, B_i) があります。「どの決勝にも、x と y の少なくとも一方が出ている」ような組 x < y の個数を求めてください。

- N, M ≤ 2×10^5

## 考え方

1回目の決勝について考えると、x か y のどちらかは **A_1 か B_1** です。だから、片方を p = A_1, B_1 の 2 通りに決めます。

p を決めたら、p の出ていない決勝だけを見ます。もう1人は、その全部に出ていなければなりません。

- p の出ていない決勝がない：もう1人は、だれでもよい（N − 1 人）
- ある：その決勝の1つ目の2人だけが候補。残りの決勝と共通するものを残す

2 通りで同じ組が出てくるかもしれないので、組を**集合**に入れて、重なりを取り除きます。

## 小さい例で確認

入力
```text
4 3
1 2
2 3
1 4
```

出力
```text
3
```

(1, 2), (1, 3), (2, 4) です。

## コード

```python
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
N, M = data[0], data[1]
games = list(zip(data[2::2], data[3::2]))
pairs = set()
for p in games[0]:
    partner = None  # None は、だれでもよい
    for a, b in games:
        if a == p or b == p:
            continue
        if partner is None:
            partner = {a, b}
        else:
            partner &= {a, b}
    if partner is None:
        partner = range(1, N + 1)
    for q in partner:
        if q != p:
            pairs.add((min(p, q), max(p, q)))
print(len(pairs))
```

計算量：O(N + M)

## 間違えやすいところ

- (A_1, B_1) の組は、2 通りの両方で数えられることがあります。

## 覚えておきたいこと

「どれにも、どちらかが入る」は、**1つ目を見て、候補を 2 つにしぼる**。
