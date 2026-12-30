# ABC333 G - Nearest Fraction

[問題ページ](https://atcoder.jp/contests/abc333/tasks/abc333_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：両側から分数ではさんでいく**

## 問題の要約

0 より大きく 1 より小さい数 r（小数点以下18桁まで）に一番近い分数 p/q（q ≤ N、約分した形）を求めてください。同じ近さなら小さい方を答えます。

- N ≤ 10^10

## 考え方

### 分数ではさむ

`0/1 < r < 1/1` から始めます。左の分数 a/b と右の分数 c/d の「間の分数」`(a + c)/(b + d)` を作り、r とくらべて、左か右を置きかえていきます（**スターン・ブロコット木**）。

この方法で、分母が N 以下の範囲で、r のすぐ左とすぐ右の分数が求まることが知られています。

### 一気に進む

1つずつ進むと、時間がかかることがあります。同じ側を続けて置きかえるときは、「何回続けられるか」を割り算で求めて、一気に進みます。

`r = R / D` として、左を k 回続けて `(a + kc)/(b + kd)` にできるのは、

- `(a + kc) × D ≤ R × (b + kd)` → `k ≤ (R b − a D) ÷ (c D − R d)`
- `b + kd ≤ N`

のときです。右も同じです。

最後に、左右の分数と r の差をくらべます。整数の掛け算でくらべれば、誤差はありません。

## 小さい例で確認

入力
```text
0.333
33
```

出力
```text
1 3
```

0.333 に近いのは 1/3 です。

## コード

```python
from fractions import Fraction


def main():
    r = Fraction(input())
    N = int(input())
    R, D = r.numerator, r.denominator
    if D <= N:
        print(R, D)
        return
    a, b, c, d = 0, 1, 1, 1  # a/b < r < c/d
    while True:
        moved = False
        # 左を進める
        k = min((R * b - a * D) // (c * D - R * d), (N - b) // d)
        if k > 0:
            a, b = a + k * c, b + k * d
            moved = True
        # 右を進める
        k = min((c * D - R * d) // (R * b - a * D), (N - d) // b)
        if k > 0:
            c, d = c + k * a, d + k * b
            moved = True
        if not moved:
            break
    if r - Fraction(a, b) <= Fraction(c, d) - r:
        print(a, b)
    else:
        print(c, d)


main()
```

計算量：O(log N)

## 間違えやすいところ

- r を小数（float）で読むと、18桁の数を正しく表せません。分数で読みます。

## 覚えておきたいこと

「一番近い分数」は、**左右の分数ではさんでいく**（スターン・ブロコット木）。
