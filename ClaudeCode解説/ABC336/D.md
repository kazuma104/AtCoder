# ABC336 D - Pyramid

[問題ページ](https://atcoder.jp/contests/abc336/tasks/abc336_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：左からの山と、右からの山の小さい方**

## 問題の要約

数列 A に対して、「どれかを1減らす」「先頭か末尾を消す」を繰り返して、`1, 2, …, k, …, 2, 1` という形（サイズ k のピラミッド）を作ります。最大のサイズを求めてください。

- N ≤ 2×10^5

## 考え方

頂上の場所を i と決めて、左側と右側を別々に考えます。

`left[i]` = 場所 i で終わる `1, 2, 3, …, x` という列の、最大の x とします。場所 i には A_i 以下の数しか置けず、直前の x より1つしか大きくできないので、

```
left[i] = min( left[i−1] + 1, A_i )
```

です。右からも同じように `right[i]` を求めます。

頂上を i にしたときのサイズは `min(left[i], right[i])` です。全部の i での最大が答えです。

## 小さい例で確認

入力
```text
5
2 2 3 1 1
```

出力
```text
2
```

left = 1, 2, 3, 1, 1、right = 2, 2, 2, 1, 1 です。

## コード

```python
N = int(input())
A = list(map(int, input().split()))


def climb(values):
    result = []
    x = 0
    for a in values:
        x = min(x + 1, a)
        result.append(x)
    return result


left = climb(A)
right = climb(A[::-1])[::-1]
print(max(min(a, b) for a, b in zip(left, right)))
```

計算量：O(N)

## 間違えやすいところ

- 減らすことはできますが、増やすことはできません。

## 覚えておきたいこと

山の形は、**左からの上りと右からの上り**を別々に計算して、小さい方を取る。
