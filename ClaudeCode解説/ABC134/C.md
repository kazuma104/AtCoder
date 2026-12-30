# ABC134 C - Exception Handling

[問題ページ](https://atcoder.jp/contests/abc134/tasks/abc134_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1番目と2番目**

## 問題の要約

N 個の数があります。それぞれの i について、A_i 以外の数の最大値を答えてください。

- N ≤ 2×10^5

## 考え方

全体で**一番大きい数**と**2番目に大きい数**だけを覚えておきます。

- A_i が一番大きい数なら、答えは2番目の数
- そうでなければ、答えは一番大きい数

一番大きい数が2個以上あるときは、並べ替えた2番目も同じ数なので、そのまま正しく動きます。

## 小さい例で確認

入力
```text
3
4
9
6
```

出力
```text
9
6
9
```

一番は 9、2番目は 6 です。9 を除いたときだけ 6 になります。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
A = [int(input()) for _ in range(N)]
ordered = sorted(A)
first, second = ordered[-1], ordered[-2]
for a in A:
    print(second if a == first else first)
```

計算量：O(N log N)

## 間違えやすいところ

- 毎回 `max` を計算すると O(N²) になります。

## 覚えておきたいこと

「1つ除いた最大値」は、**上位2つ**だけで答えられる。
