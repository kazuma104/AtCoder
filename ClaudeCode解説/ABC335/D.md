# ABC335 D - Loong and Takahashi

[問題ページ](https://atcoder.jp/contests/abc335/tasks/abc335_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：外側からうずまきに進む**

## 問題の要約

N×N（N は奇数）のマスの中央に高橋君を置き、残りのマスに 1〜N²−1 を、連続する番号が隣り合うように置いてください。

- N ≤ 45

## 考え方

左上から始めて、右 → 下 → 左 → 上 と、**うずまき**の形に進めば、最後にちょうど中央に着きます。

進み方は、

1. 今の向きに1マス進もうとする
2. 外に出るか、もう番号が書いてあれば、右に曲がってから進む

の繰り返しです。最後の番号 `N²` が中央に来るので、それを `T` に変えます。

## 小さい例で確認

入力
```text
3
```

出力
```text
1 2 3
8 T 4
7 6 5
```

うずまきの最後が中央です。

## コード

```python
N = int(input())
grid = [[0] * N for _ in range(N)]
moves = [(0, 1), (1, 0), (0, -1), (-1, 0)]
i = j = d = 0
for number in range(1, N * N + 1):
    grid[i][j] = number
    if number == N * N:
        grid[i][j] = "T"
        break
    a, b = i + moves[d][0], j + moves[d][1]
    if not (0 <= a < N and 0 <= b < N and grid[a][b] == 0):
        d = (d + 1) % 4  # 右に曲がる
        a, b = i + moves[d][0], j + moves[d][1]
    i, j = a, b
for row in grid:
    print(*row)
```

計算量：O(N²)

## 間違えやすいところ

- 答えは何通りもあります。どれを出力しても正解です。

## 覚えておきたいこと

うずまきは、「**進めなければ右に曲がる**」で作れる。
