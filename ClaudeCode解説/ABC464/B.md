# ABC464 B - Crop

[問題ページ](https://atcoder.jp/contests/abc464/tasks/abc464_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：黒のある範囲を切り取る**

## 問題の要約

H×W の白黒の画像から、上下左右のはしの、全部白い行と列を取り除いて出力してください（黒は 1 つ以上ある）。

## 考え方

残るのは、黒 `#` のある一番上の行から一番下の行まで、一番左の列から一番右の列までです。黒の場所を全部集めて、最小と最大を求めます。

## 小さい例で確認

入力
```text
4 5
.....
..#..
.#...
.....
```

出力
```text
.#
#.
```

2〜3 行目、2〜3 列目です。

## コード

```python
H, W = map(int, input().split())
C = [input() for _ in range(H)]
P = [(i, j) for i in range(H) for j in range(W) if C[i][j] == "#"]
a = min(i for i, j in P)
b = max(i for i, j in P)
c = min(j for i, j in P)
d = max(j for i, j in P)
for r in C[a:b + 1]:
    print(r[c:d + 1])
```

計算量：O(HW)

## 間違えやすいところ

- 途中にある全部白い行や列は、取り除きません。

## 覚えておきたいこと

囲む最小の長方形は、**行と列の最小・最大**。
