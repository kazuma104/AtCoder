# ABC057 B - Checkpoints

[問題ページ](https://atcoder.jp/contests/abc057/tasks/abc057_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番近い番号を選ぶ**

## 問題の要約

N 人の学生と、M 個のチェックポイントの座標があります。それぞれの学生について、マンハッタン距離（横の差 + 縦の差）が一番近いチェックポイントの番号を求めてください。同じ距離なら、番号の小さい方です。

- N, M ≤ 50

## 考え方

学生ごとに、全部のチェックポイントとの距離を調べます。

「同じ距離なら番号の小さい方」は、`(距離, 番号)` の組の `min` を取れば、自動的に守られます。組の比較は、まず 1 つ目、同じなら 2 つ目でくらべるからです。

## 小さい例で確認

入力
```text
2 2
2 0
0 0
-1 0
1 0
```

出力
```text
2
1
```

2 人目は、どちらも距離 1 なので、番号の小さい 1 です。

## コード

```python
N, M = map(int, input().split())
students = [tuple(map(int, input().split())) for _ in range(N)]
points = [tuple(map(int, input().split())) for _ in range(M)]
for a, b in students:
    print(min((abs(a - c) + abs(b - d), j + 1) for j, (c, d) in enumerate(points))[1])
```

計算量：O(NM)

## 間違えやすいところ

- 番号は 1 から始まります。

## 覚えておきたいこと

「同点なら番号の小さい方」は、**(値, 番号) の組で `min`**。
