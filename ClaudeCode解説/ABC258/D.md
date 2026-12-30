# ABC258 D - Trophy

[問題ページ](https://atcoder.jp/contests/abc258/tasks/abc258_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：どこまで進むかを決める**

## 問題の要約

N 個のステージがあり、i 番目は初回が `A_i + B_i` 分、2回目以降は `B_i` 分です。i をクリアすると i+1 が遊べます。合計 X 回クリアする最小の時間を求めてください。

- N ≤ 2×10^5、X ≤ 10^9

## 考え方

ステージ i まで進むと決めたとします。1〜i を1回ずつクリアする時間は `Σ(A + B)` です。

残りの `X − i` 回は、1〜i の中で **B が一番小さいステージ**を繰り返すのが一番良いです。

```
Σ_{j≤i}(A_j + B_j) + (X − i) × min(B_1〜B_i)
```

i を1つずつ増やしながら、合計と最小を更新して、全体の最小を求めます。i は X 以下でなければなりません。

## 小さい例で確認

入力
```text
3 4
3 4
2 3
4 2
```

出力
```text
18
```

ステージ2まで進むと 12 + 2 × 3 = 18 です。

## コード

```python
import sys
input = sys.stdin.readline

N, X = map(int, input().split())
best = 10**20
total = 0
smallest = 10**10
for i in range(1, min(N, X) + 1):
    a, b = map(int, input().split())
    total += a + b
    smallest = min(smallest, b)
    best = min(best, total + (X - i) * smallest)
print(best)
```

計算量：O(N)

## 間違えやすいところ

- X が N より小さいとき、X 番目より先のステージまでは進めません。

## 覚えておきたいこと

「どこまで進むか」を決めると、**残りは一番安いものの繰り返し**。
