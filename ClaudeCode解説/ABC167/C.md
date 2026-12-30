# ABC167 C - Skill Up

[問題ページ](https://atcoder.jp/contests/abc167/tasks/abc167_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：買う本を全部試す**

## 問題の要約

N 冊の参考書があり、それぞれ値段と、M 個のアルゴリズムの理解度の上がり方が決まっています。全部の理解度を X 以上にする最小の金額を求めてください（無理なら −1）。

- N, M ≤ 12

## 考え方

本ごとに「買う・買わない」の2通りなので、全部で `2^12 = 4096` 通りです。全部試します。

それぞれの買い方で、値段の合計と、理解度の合計を計算します。全部が X 以上なら、金額の最小値を更新します。

## 小さい例で確認

入力
```text
2 2 10
5 10 0
7 0 10
```

出力
```text
12
```

2冊とも必要です。

## コード

```python
N, M, X = map(int, input().split())
books = [list(map(int, input().split())) for _ in range(N)]

best = -1
for state in range(1 << N):
    total = [0] * (M + 1)  # [値段, 理解度1, 理解度2, ...]
    for i in range(N):
        if state >> i & 1:
            total = [t + b for t, b in zip(total, books[i])]
    if min(total[1:]) >= X and (best == -1 or total[0] < best):
        best = total[0]
print(best)
```

計算量：O(2^N × NM)

## 間違えやすいところ

- 1冊も買わない場合も調べますが、X ≥ 1 なので条件を満たしません。

## 覚えておきたいこと

12個くらいの「選ぶ・選ばない」は **bit全探索**。
