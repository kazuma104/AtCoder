# ABC249 A - Jogging

[問題ページ](https://atcoder.jp/contests/abc249/tasks/abc249_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：周期の商と余り**

## 問題の要約

高橋は「A 秒間、秒速 B で進み、C 秒休む」を、青木は「D 秒間、秒速 E で進み、F 秒休む」をくり返します。X 秒後に遠い方を求めてください。

## 考え方

進んだ時間を計算します。1 周期は `A + C` 秒で、

- 完全な周期：`X // (A + C)` 回、それぞれ A 秒進む
- 残り：`X % (A + C)` 秒のうち、進むのは `min(A, 残り)` 秒

同じ計算を 2 人分するので、関数にします。

## 小さい例で確認

入力
```text
4 3 3 6 2 5 10
```

出力
```text
Takahashi
```

高橋は 7 秒で 21、青木は 6 秒で 12 です。

## コード

```python
def dist(a, b, c, x):
    q, r = divmod(x, a + c)
    return (q * a + min(a, r)) * b

A, B, C, D, E, F, X = map(int, input().split())
t = dist(A, B, C, X)
a = dist(D, E, F, X)
if t > a:
    print("Takahashi")
elif t < a:
    print("Aoki")
else:
    print("Draw")
```

計算量：O(1)

## 間違えやすいところ

- 余りの時間が A 秒より長いときは、A 秒だけ進みます。

## 覚えておきたいこと

周期のある動きは、**商 × 1周期 + 余り**。
