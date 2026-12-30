# ABC091 C - 2D Plane 2N Points

[問題ページ](https://atcoder.jp/contests/abc091/tasks/arc092_a) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：貪欲法**

## 問題の要約

赤い点と青い点が N 個ずつあります。赤の x も y も青より小さいとき、ペアになれます。ペアの最大数を求めてください。

- N ≤ 100、座標は全部違う

## 考え方

青い点を **x の小さい順**に見ます。x が小さい青い点ほど、組める赤い点が少ないので、先に相手を決めます。

組める赤い点（x も y も小さい）が複数あるときは、**y が一番大きい**ものを選びます。

- 後の青い点は x がもっと大きいので、x の条件は、残った赤い点も全部満たします
- 残るのは y の条件だけです。y の小さい赤い点を残しておく方が、後で使いやすくなります

## 小さい例で確認

入力
```text
2
1 1
0 3
2 2
4 5
```

出力
```text
2
```

青 (2,2) は赤 (1,1) と、青 (4,5) は赤 (0,3) と組めます。

## コード

```python
N = int(input())
red = [tuple(map(int, input().split())) for _ in range(N)]
blue = sorted(tuple(map(int, input().split())) for _ in range(N))

pairs = 0
for c, d in blue:  # x の小さい順
    partners = [(b, a) for a, b in red if a < c and b < d]
    if partners:
        b, a = max(partners)  # y が一番大きい赤い点
        red.remove((a, b))
        pairs += 1
print(pairs)
```

計算量：O(N²)

## 間違えやすいところ

- 適当な順番で組んでいくと、最大にならないことがあります。

## 覚えておきたいこと

**選択肢の少ないものから**決め、**後で使いにくいものから**使う。
