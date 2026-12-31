# ABC408 C - Not All Covered

[問題ページ](https://atcoder.jp/contests/abc408/tasks/abc408_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番手うすな城壁を探す**

## 問題の要約

N 個の城壁があり、砲台 i は L_i〜R_i 番の城壁を守っています。守られていない城壁ができるようにするために、壊す砲台の最小の数を求めてください。

- N ≤ 10^6、M ≤ 2×10^5

## 考え方

城壁 x を「守られていない」状態にするには、x を守っている砲台を**全部**壊す必要があります。だから答えは、「城壁を守っている砲台の数」の最小です。

守っている数は、**いもす法**で求めます。L_i に +1、R_i + 1 に −1 を書いて、左から足していきます。

## 小さい例で確認

入力
```text
5 4
1 3
2 5
3 4
1 5
```

出力
```text
2
```

城壁 1 は2つ、2 は3つ、3 は4つ、4 は3つ、5 は2つの砲台に守られています。

## コード

```python
import sys
input = sys.stdin.readline
from itertools import accumulate

N, M = map(int, input().split())
change = [0] * (N + 2)
for _ in range(M):
    l, r = map(int, input().split())
    change[l] += 1
    change[r + 1] -= 1
print(min(list(accumulate(change))[1:N + 1]))
```

計算量：O(N + M)

## 間違えやすいところ

- 0 番と N + 1 番は、城壁ではないので入れません。

## 覚えておきたいこと

区間の重なりの数は**いもす法**。
