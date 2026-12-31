# ABC238 D - AND and SUM

[問題ページ](https://atcoder.jp/contests/abc238/tasks/abc238_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：両方1の桁を先に引く**

## 問題の要約

0 以上の整数 a, s が与えられます。`x AND y = a` かつ `x + y = s` となる 0 以上の整数 x, y があるか答えてください（T 個）。

- a, s < 2^60

## 考え方

AND が a なので、x と y は、どちらも「a の 1 のビット」を持っています。これだけで合計は `2a` になります。

残りの `r = s − 2a` を、ほかのビットで作ります。a 以外のビットでは、x と y の**片方だけ**が 1 になれます（両方 1 だと AND に入ってしまう）。だから、

- `r ≥ 0`
- r と a が**同じビットを持たない**（`r AND a = 0`）

なら、x = a + r、y = a とすればできます。

## 小さい例で確認

入力
```text
2
1 8
4 2
```

出力
```text
Yes
No
```

1つ目は r = 6 で、x = 7, y = 1 です。

## コード

```python
import sys
input = sys.stdin.readline

for _ in range(int(input())):
    a, s = map(int, input().split())
    r = s - 2 * a
    print("Yes" if r >= 0 and r & a == 0 else "No")
```

計算量：O(T)

## 間違えやすいところ

- `r & a == 0` は、Python では `(r & a) == 0` の意味になります（C++ などでは、かっこが必要）。

## 覚えておきたいこと

`x + y = 2 × (x AND y) + (x XOR y)` という関係を使う。
