# ABC279 C - RANDOM

[問題ページ](https://atcoder.jp/contests/abc279/tasks/abc279_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：列を並べ替えてくらべる**

## 問題の要約

H×W の図形 S の列を並べ替えて、T と同じにできるか判定してください。

- H × W ≤ 4×10^5

## 考え方

列を自由に並べ替えられるので、大事なのは「どんな列が何本ずつあるか」だけです。

それぞれの列を文字列にして、S の列と T の列を**どちらも小さい順に並べ替え**、同じになるかをくらべます。

Python では、`zip(*S)` で行と列を入れかえられます。

## 小さい例で確認

入力
```text
2 3
##.
.#.
.##
..#
```

出力
```text
Yes
```

S の列は「#.」「##」「..」、T の列は「..」「#.」「##」です。

## コード

```python
H, W = map(int, input().split())
S = [input() for _ in range(H)]
T = [input() for _ in range(H)]
columns_s = sorted("".join(c) for c in zip(*S))
columns_t = sorted("".join(c) for c in zip(*T))
print("Yes" if columns_s == columns_t else "No")
```

計算量：O(HW log W)

## 間違えやすいところ

- 並べ替えられるのは列だけです。行は動かせません。

## 覚えておきたいこと

自由に並べ替えられるもの同士は、**両方を並べ替えてからくらべる**。
