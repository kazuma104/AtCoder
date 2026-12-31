# ABC295 B - Bombs

[問題ページ](https://atcoder.jp/contests/abc295/tasks/abc295_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：新しい盤面に結果を書く**

## 問題の要約

R×C の盤面に、壁 `#`、空き `.`、威力 1〜9 の爆弾があります。全部の爆弾が同時に爆発し、縦と横の距離の合計が威力以下のマスは空きになります。爆発後の盤面を出力してください。

- R, C ≤ 20

## 考え方

爆弾は同時に爆発するので、**もとの盤面を見ながら、別の盤面に結果を書きます**。

全部の爆弾について、全部のマスとの距離を調べても、`400 × 400 = 16 万` 回です。

## 小さい例で確認

入力
```text
4 4
.#..
.#..
.###
.1##
```

出力
```text
.#..
.#..
..##
...#
```

爆弾のとなりの壁が消えます。

## コード

```python
R, C = map(int, input().split())
B = [input() for _ in range(R)]
ans = [list(row) for row in B]
for i in range(R):
    for j in range(C):
        if B[i][j].isdigit():
            p = int(B[i][j])
            for x in range(R):
                for y in range(C):
                    if abs(x - i) + abs(y - j) <= p:
                        ans[x][y] = "."
for row in ans:
    print("".join(row))
```

計算量：O(R² C²)

## 間違えやすいところ

- 同じ盤面を書きかえると、まだ爆発していない爆弾が消えてしまいます。

## 覚えておきたいこと

「同時に」は、**もとの状態を残しておく**。
