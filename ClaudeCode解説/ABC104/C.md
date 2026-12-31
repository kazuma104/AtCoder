# ABC104 C - All Green

[問題ページ](https://atcoder.jp/contests/abc104/tasks/abc104_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：bit全探索 + 貪欲法**

## 問題の要約

配点 100i 点の問題が p_i 問あり、全部解くとボーナス c_i 点がもらえます。合計を G 点以上にするために解く、最小の問題数を求めてください。

- 配点の種類 D ≤ 10

## 考え方

### 全部解く配点を決める

「どの配点を全部解くか」は 2^10 = 1024 通りなので、全部試します。

### 残りは高い配点から

まだ G 点に足りなければ、全部は解かない配点の中で、**一番高い配点**の問題を必要な数だけ解きます。

ボーナスなしで解くなら、高い配点の方が得です。一番高い配点で全部解いても足りない場合は、それは「全部解く」場合として別に調べているので、ここでは無視してかまいません。

## 小さい例で確認

入力
```text
2 700
3 500
5 800
```

出力
```text
3
```

100点の問題を3問全部解くと、300+500 = 800点です。

## コード

```python
D, G = map(int, input().split())
problems = [tuple(map(int, input().split())) for _ in range(D)]

best = float("inf")
for bits in range(1 << D):
    score = 0
    count = 0
    highest = -1  # 全部は解かない配点の中で一番高いもの
    for i, (p, c) in enumerate(problems):
        if bits >> i & 1:
            score += 100 * (i + 1) * p + c
            count += p
        else:
            highest = i
    if score < G and highest >= 0:
        point = 100 * (highest + 1)
        need = (G - score + point - 1) // point  # 切り上げ
        if need < problems[highest][0]:
            count += need
            score += need * point
    if score >= G:
        best = min(best, count)
print(best)
```

計算量：O(2^D × D)

## 間違えやすいところ

- 残りで解く数が、その配点の問題数を超えないようにします。

## 覚えておきたいこと

「全部やるかどうか」を**bit全探索**で決め、残りは貪欲に。
