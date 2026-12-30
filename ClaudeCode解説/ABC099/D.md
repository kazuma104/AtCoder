# ABC099 D - Good Grid

[問題ページ](https://atcoder.jp/contests/abc099/tasks/abc099_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：種類をまとめる**

## 問題の要約

N×N のマス目を塗り替えて、`(i+j) を3で割った余り` が同じマスは同じ色、違えば違う色になるようにします。色を X から Y に変えると D[X][Y] の違和感があります。合計の最小値を求めてください。

- N ≤ 500、色は30色以下

## 考え方

マスは、余り 0, 1, 2 の3つのグループに分かれます。グループごとに1色を選び、3色は全部違うものにします。

### ① グループごとに色を数える

マスは25万個ありますが、グループごとに「今の色が何個あるか」を数えれば、30種類ずつにまとまります。

### ② 塗る費用の表

グループ g を色 Y に塗る費用は、`Σ (個数) × D[X][Y]` です。全部で 3×30 個を計算しておきます。

### ③ 3色を全部試す

違う3色の選び方は 30×29×28 = 24360 通りです。

## 小さい例で確認

入力
```text
2 3
0 1 1
1 0 1
1 4 0
1 2
3 3
```

出力
```text
3
```

余り2のマスは (1,1)、余り0は (1,2) と (2,1)、余り1は (2,2) です。余り0を色3（費用1）、余り1を色1（費用1）、余り2を色2（費用1）にすると、合計 3 で最小です。

## コード

```python
import sys
from collections import Counter
from itertools import permutations
input = sys.stdin.readline

N, C = map(int, input().split())
D = [list(map(int, input().split())) for _ in range(C)]

groups = [Counter() for _ in range(3)]
for i in range(N):
    for j, color in enumerate(map(int, input().split())):
        groups[(i + j) % 3][color - 1] += 1

# cost[g][y] = グループ g を全部、色 y に塗る費用
cost = [
    [sum(count * D[x][y] for x, count in g.items()) for y in range(C)]
    for g in groups
]

print(min(
    cost[0][a] + cost[1][b] + cost[2][c]
    for a, b, c in permutations(range(C), 3)
))
```

計算量：O(N² + C³)

## 間違えやすいところ

- `(i+j) を3で割った余り` は、i と j を0から数えても1から数えても、グループの分かれ方は同じです。
- 3つの色は全部違う必要があります。

## 覚えておきたいこと

マスが多くても、**(グループ, 色) の種類**にまとめれば少ない。
