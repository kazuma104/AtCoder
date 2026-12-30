# ABC430 E - Shift String

[問題ページ](https://atcoder.jp/contests/abc430/tasks/abc430_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：A を2周分ならべて、B を探す**

## 問題の要約

0 と 1 の文字列 A, B があります。「A の先頭の文字を末尾に移す」ことを何回行えば、A = B になりますか。最小の回数を求めてください（できなければ −1、長さの合計は 10^6 以下）。

## 考え方

A を k 回回した文字列は、`A + A` の k 文字目から始まる、長さ |A| の部分です。だから、**A + A の中で、B が初めて出てくる場所**が答えです。

文字列の中から文字列を探すには、**KMP 法**を使います。B について、「i 文字目まで合っていて、次が合わなかったとき、何文字合っている状態にもどればよいか」を先に計算しておくと、A + A を1回通るだけで見つかります。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3
1001101
1100110
11111
00000
0101
1010
```

出力
```text
6
-1
1
```

1つ目は、10011011001101 の中で、1100110 が（0 から数えて）6 文字目から始まります。

## コード

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    out = []
    for t in range(int(data[0])):
        A, B = data[1 + 2 * t], data[2 + 2 * t]
        n = len(A)
        # back[i] = B の最初の i 文字の、前と後ろが同じ部分の最大の長さ
        back = [0] * (n + 1)
        back[0] = -1
        j = -1
        for i in range(n):
            while j >= 0 and B[i] != B[j]:
                j = back[j]
            j += 1
            back[i + 1] = j
        ans = -1
        j = 0
        for i in range(2 * n - 1):
            c = A[i] if i < n else A[i - n]
            while j >= 0 and c != B[j]:
                j = back[j]
            j += 1
            if j == n:
                ans = i - n + 1
                break
        out.append(ans)
    print("\n".join(map(str, out)))


main()
```

計算量：O(|A|)

## 間違えやすいところ

- 回すたびにくらべると、`|A|²` 回になります。

## 覚えておきたいこと

「回して同じになるか」は、**2周分の中で探す**。文字列の検索は KMP 法。
