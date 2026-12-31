# ABC226 C - Martial artist

[問題ページ](https://atcoder.jp/contests/abc226/tasks/abc226_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：必要なものを後ろからたどる**

## 問題の要約

技 i を覚えるには、時間 T_i と、いくつかの技（番号は i より小さい）が必要です。技 N を覚えるための最小の時間を求めてください。

- N ≤ 2×10^5

## 考え方

技 N から逆にたどって、**必要な技に印**を付けます。

必要な技の番号は、必ず自分より小さいので、N から 1 へ順に見れば大丈夫です。印の付いた技を見たら、時間を足し、その技に必要な技に印を付けます。

## 小さい例で確認

入力
```text
3
3 0
5 1 1
7 1 1
```

出力
```text
10
```

技3と技1で 7+3 = 10 です。技2はいりません。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
skills = [list(map(int, input().split())) for _ in range(N)]
need = [False] * (N + 1)
need[N] = True
total = 0
for i in range(N, 0, -1):
    if need[i]:
        T, K, *A = skills[i - 1]
        total += T
        for a in A:
            need[a] = True
print(total)
```

計算量：O(N + K の合計)

## 間違えやすいところ

- 同じ技が何回も必要になっても、覚えるのは1回だけです。

## 覚えておきたいこと

「必要なものだけ」は、**目標から逆にたどる**。
