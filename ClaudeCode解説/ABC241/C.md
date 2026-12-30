# ABC241 C - Connect 6

[問題ページ](https://atcoder.jp/contests/abc241/tasks/abc241_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：長さ6の窓の黒を数える**

## 問題の要約

N×N のマスのうち、白いマスを2つまで黒に塗れます。縦・横・ななめのどれかに、黒が6つ以上続くようにできるか判定してください。

- N ≤ 1000

## 考え方

黒を6つ続けるには、「続いた6マスの中に、もともと黒が**4つ以上**ある」場所があればよいです（残りの2つ以下を塗る）。

6マスの場所は、100万マス × 4方向くらいなので、約2400万回の確認です。numpy で「1マスずつずらした表を6枚足す」と、まとめて計算できます。

- 横：`A[i][j] + A[i][j+1] + … + A[i][j+5]`
- 縦：行をずらす
- 右下ななめ：行と列を両方ずらす
- 左下ななめ：左右を反対にした表で、右下ななめと同じ計算

## 小さい例で確認

入力
```text
6
......
.#....
..#...
...#..
....#.
......
```

出力
```text
Yes
```

ななめに4つ並んでいるので、両端を塗れば6つになります。

## コード

```python
import numpy as np

N = int(input())
A = np.array([[c == "#" for c in input()] for _ in range(N)], dtype=np.int64)
M = N - 5  # 6 マス並びの始まりの数

best = 0
best = max(best, sum(A[:, k:k + M] for k in range(6)).max())  # 横
best = max(best, sum(A[k:k + M, :] for k in range(6)).max())  # 縦
B = A[:, ::-1]  # 左右を反対にしたもの
best = max(best, sum(A[k:k + M, k:k + M] for k in range(6)).max())  # ななめ
best = max(best, sum(B[k:k + M, k:k + M] for k in range(6)).max())
print("Yes" if best >= 4 else "No")
```

計算量：O(N² × 24)

## 間違えやすいところ

- ななめは2種類（右下と左下）あります。

## 覚えておきたいこと

「あと2つ足せばよい」は、**窓の中の足りない数が 2 以下**かを調べる。
