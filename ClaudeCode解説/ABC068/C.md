# ABC068 C - Cat Snuke and a Voyage

[問題ページ](https://atcoder.jp/contests/abc068/tasks/arc079_a) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：集合の共通部分**

## 問題の要約

N 個の島と M 本の定期便があります。1番から N 番へ、定期便を**ちょうど2回**使って行けるか判定してください。

- N, M ≤ 2×10^5

## 考え方

2回で行けるのは、間に島 x があって、「1 と x」「x と N」の両方の便があるときです。

- 1 から直接行ける島の集合
- N から直接行ける島の集合

を作り、共通の島があれば可能です。

## 小さい例で確認

入力
```text
4 3
1 2
2 3
2 4
```

出力
```text
POSSIBLE
```

1から行けるのは {2}、4から行けるのは {2} で、2 が共通です。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
from_start = set()
from_goal = set()
for _ in range(M):
    a, b = map(int, input().split())
    if a == 1:
        from_start.add(b)
    if b == N:
        from_goal.add(a)
print("POSSIBLE" if from_start & from_goal else "IMPOSSIBLE")
```

計算量：O(M)

## 間違えやすいところ

- `a < b` が保証されているので、1 は必ず a に、N は必ず b に出てきます。

## 覚えておきたいこと

「間に1つはさむ」は、**両側の集合の共通部分**を調べる。
