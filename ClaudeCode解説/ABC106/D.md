# ABC106 D - AtCoder Express 2

[問題ページ](https://atcoder.jp/contests/abc106/tasks/abc106_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：二次元累積和**

## 問題の要約

都市 1〜N の線路を M 本の列車が走り、列車 i の区間は [L_i, R_i] です。「区間 [p, q] に完全に含まれる列車は何本か」に Q 回答えてください。

- N ≤ 500、M ≤ 2×10^5、Q ≤ 10^5

## 考え方

N が500と小さいので、`(L, R)` を**表のマス**と考えます。列車1本ごとに、L 行 R 列に +1 します。

質問は「L ≥ p、R ≤ q の範囲の合計」です。L ≤ R なので、L も R も p 以上 q 以下の正方形の合計と同じです。

長方形の範囲の合計は、**二次元累積和**で求まります。`T[i][j]` を「i 行目まで、j 列目までの合計」とすると、

```
答え = T[q][q] − T[p−1][q] − T[q][p−1] + T[p−1][p−1]
```

L が p 以上のものだけにしたいので、`T[q][q] − T[p−1][q]` だけで十分です。R < p の列車は、L ≥ p になれないからです。

## 小さい例で確認

入力
```text
3 4 2
1 2
2 3
1 1
3 3
1 2
2 3
```

出力
```text
2
2
```

[1,2] に含まれるのは (1,2) と (1,1)、[2,3] に含まれるのは (2,3) と (3,3) です。

## コード

```python
import sys
input = sys.stdin.readline

N, M, Q = map(int, input().split())
T = [[0] * (N + 1) for _ in range(N + 1)]
for _ in range(M):
    L, R = map(int, input().split())
    T[L][R] += 1

# 二次元累積和にする
for i in range(1, N + 1):
    for j in range(1, N + 1):
        T[i][j] += T[i - 1][j] + T[i][j - 1] - T[i - 1][j - 1]

for _ in range(Q):
    p, q = map(int, input().split())
    print(T[q][q] - T[p - 1][q])
```

計算量：O(N² + M + Q)

## 間違えやすいところ

- 質問のたびに列車を全部調べると、2×10^10 回になります。

## 覚えておきたいこと

区間 (L, R) は、**平面の点**と見ることができる。
