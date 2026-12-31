# ABC390 D - Stone XOR

[問題ページ](https://atcoder.jp/contests/abc390/tasks/abc390_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：グループ分けを全部作る**

## 問題の要約

N 個の袋に石が入っています。袋の中身を全部、別の袋へ移すことを何回でもできます。最後の、全部の袋の石の数の XOR は、何通りありますか。

- N ≤ 12

## 考え方

袋をまとめていくので、最後の状態は、「N 個の袋をいくつかの**グループに分けて**、グループごとに合計したもの」です。空の袋は 0 なので、XOR に関係しません。

グループ分けの方法は、N = 12 でも約421万通り（**ベル数**）なので、全部作れます。

袋の集合 S（ビットで表す）について、

`f[S]` = S をグループに分けたときの、XOR の値の一覧

とします。S の中で番号が一番大きい袋が入るグループ T を決めると、残りは `f[S − T]` なので、

```
f[S] = 全部の T について、 f[S − T] の各要素 XOR （T の石の合計） を集めたもの
```

一番大きい袋を必ず T に入れるので、同じ分け方が2回出ることはありません。numpy でまとめて計算し、最後に並べ替えて、種類を数えます。

## 小さい例で確認

入力
```text
3
2 5 7
```

出力
```text
3
```

2 XOR 5 XOR 7 = 0、7 XOR 7 = 0、9 XOR 5 = 12、2 XOR 12 = 14、14 なので、0, 12, 14 の3通りです。

## コード

```python
import numpy as np

N = int(input())
A = list(map(int, input().split()))
total = [0] * (1 << N)
for S in range(1, 1 << N):
    low = S & -S
    total[S] = total[S ^ low] + A[low.bit_length() - 1]
f = [np.zeros(1, dtype=np.int64)] + [None] * ((1 << N) - 1)
full = (1 << N) - 1
for S in range(1, 1 << N):
    if S >> N - 1 and S != full:
        continue  # 最後の袋を含むものは、全体だけでよい
    top = 1 << S.bit_length() - 1
    rest = S ^ top
    parts = []
    T = rest
    while True:  # rest の部分集合 T を全部試す
        parts.append(f[rest ^ T] ^ total[T | top])
        if T == 0:
            break
        T = (T - 1) & rest
    f[S] = np.concatenate(parts)
result = np.sort(f[full])
print(1 + int((result[1:] != result[:-1]).sum()))
```

計算量：O(ベル数 + 3^N)（N = 12 で約421万）

## 間違えやすいところ

- 操作の順番を全部試すと、同じ結果が何回も出てきて、間に合いません。

## 覚えておきたいこと

まとめる操作の結果は、**グループ分け**。12 個くらいなら、全部作れる。
