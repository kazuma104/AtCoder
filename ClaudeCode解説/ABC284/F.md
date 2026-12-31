# ABC284 F - ABCBAC

[問題ページ](https://atcoder.jp/contests/abc284/tasks/abc284_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：後ろ半分を逆にすると、回転になる**

## 問題の要約

長さ N の文字列 S と整数 i から、「S の最初の i 文字」「S を逆にしたもの」「S の残り N − i 文字」をつなげて、長さ 2N の文字列を作ります。それが T になるような S と i を1組求めてください（なければ −1）。

- N ≤ 10^6

## 考え方

S の最初の i 文字を A、残りを B とします。S を逆にすると `逆B + 逆A` なので、

```
T = A + 逆B + 逆A + B
```

です。T の前半を X、後半を**逆にしたもの**を Y とすると、

```
X = A + 逆B
Y = 逆B + A
```

となります。つまり、**Y は X を i 文字だけ回したもの**です。

だから、X を2つつなげた文字列 `X + X` の中から Y を探し、見つかった場所が i です。探すのには、**KMP 法**（文字列を O(長さ) で探す方法）を使います。

i が分かれば、`S = (T の最初の i 文字) + (T の最後の N − i 文字)` です。

## 小さい例で確認

入力
```text
3
abcbac
```

出力
```text
abc
2
```

X = abc、Y = cab（後ろ半分 bac の逆）で、2文字回したものです。

## コード

```python
def main():
    N = int(input())
    T = input()
    X = T[:N]
    Y = T[N:][::-1]
    # KMP 法: fail[k] = Y の最初の k 文字の、前と後ろで同じ部分の長さ
    fail = [0] * (N + 1)
    fail[0] = -1
    j = -1
    for k in range(N):
        while j >= 0 and Y[k] != Y[j]:
            j = fail[j]
        j += 1
        fail[k + 1] = j
    j = 0
    for k, c in enumerate(X + X):
        while j >= 0 and (j == N or Y[j] != c):
            j = fail[j]
        j += 1
        if j == N:
            i = k - N + 1
            print(T[:i] + T[N + i:])
            print(i)
            return
    print(-1)


main()
```

計算量：O(N)

## 間違えやすいところ

- 「回した文字列かどうか」を N 通り全部くらべると、`N²` で間に合いません。

## 覚えておきたいこと

「回すと同じになるか」は、**2つつなげた文字列の中から探す**。
