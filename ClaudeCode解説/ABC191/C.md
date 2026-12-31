# ABC191 C - Digital Graffiti

[問題ページ](https://atcoder.jp/contests/abc191/tasks/abc191_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：角の数を数える**

## 問題の要約

マス目の黒いマスが1つの多角形になっています。何角形かを答えてください。

- H, W ≤ 10

## 考え方

多角形の辺の数と角の数は同じです。だから、**角の数**を数えます。

マス目の線が交わる点を1つずつ見て、その周りの4マス（2×2）を調べます。

- 黒が 1個 → 外に出っ張った角
- 黒が 3個 → 内にへこんだ角
- それ以外（0, 2, 4個）→ 角ではない

## 小さい例で確認

入力
```text
3 4
....
.##.
....
```

出力
```text
4
```

横に長い長方形なので4つの角があります。

## コード

```python
H, W = map(int, input().split())
S = [input() for _ in range(H)]
corners = 0
for i in range(H - 1):
    for j in range(W - 1):
        black = (S[i][j:j + 2] + S[i + 1][j:j + 2]).count("#")
        if black == 1 or black == 3:
            corners += 1
print(corners)
```

計算量：O(HW)

## 間違えやすいところ

- へこんだ角（黒が3個）を忘れやすいです。

## 覚えておきたいこと

図形の辺の数は、**角の数**と同じ。角は 2×2 のマスで見つかる。
