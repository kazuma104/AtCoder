# ABC452 G - 221 Substring

[問題ページ](https://atcoder.jp/contests/abc452/tasks/abc452_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：かたまりを1文字にして、違う部分文字列を数える**

## 問題の要約

「同じ値が続くかたまりの長さが、いつもその値と同じ」数列（2,2,3,3,3,1 など）を 221 数列といいます。A の連続部分列で、221 数列であるものの種類の数を求めてください。

- N ≤ 5×10^5、A_i ≤ 9

## 考え方

### かたまりを1文字に

A を、同じ値の続くかたまりに分けます。値 v のかたまりの長さを m とします。221 数列の途中のかたまりは、A のかたまりと、ぴったり同じでなければなりません。はしのかたまりは、一部だけを使えます。

- m < v：使えない。ここで切れる
- m = v：どこでも使える
- m > v：**はしにだけ**使える。前の列の最後と、次の列の最初になれる

221 数列は、「値の並び」だけで決まります（2,2,3,3,3 なら「23」）。だから、A を上の規則で、いくつかの「値の文字列」に切り分けると、答えは「**どれかの文字列の部分文字列として出てくるものの種類の数**」です。

### 違う部分文字列の個数

**接尾辞オートマトン**を使います。文字列を1文字ずつ加えながら、全部の部分文字列を表す、頂点が 2N 個以下のグラフを作る方法です。頂点ごとに「表す部分文字列の、最大の長さ」と「1つ短いグループへのリンク」があり、

```
種類の数 = Σ（自分の最大の長さ − リンク先の最大の長さ）
```

文字列がいくつもあるときは、1つ終わるごとに最初の頂点にもどって続けます。すでに同じ道があるときは、新しい頂点を作らずに、それを使います。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
7
2 2 1 1 2 2 2
```

出力
```text
4
```

「21」と「12」に分かれるので、1, 2, 21, 12 の 4 種類です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = data[1:]
    size = 2 * N + 10
    go = [0] * (10 * size)  # go[10 v + c] = 頂点 v から文字 c で行く先（0 はなし）
    link = [0] * size
    length = [0] * size
    count = 2  # 頂点 1 が最初の頂点
    last = 1

    def extend(last, c, count):
        q = go[10 * last + c]
        if q and length[q] == length[last] + 1:
            return q, count
        if not q:
            new = count
            count += 1
            length[new] = length[last] + 1
            p = last
            while p and not go[10 * p + c]:
                go[10 * p + c] = new
                p = link[p]
            if p == 0:
                link[new] = 1
                return new, count
            q = go[10 * p + c]
            if length[q] == length[p] + 1:
                link[new] = q
                return new, count
        else:
            new = 0
            p = last
        copy = count  # q を 2 つに分ける
        count += 1
        length[copy] = length[p] + 1
        for x in range(1, 10):
            go[10 * copy + x] = go[10 * q + x]
        link[copy] = link[q]
        link[q] = copy
        while p and go[10 * p + c] == q:
            go[10 * p + c] = copy
            p = link[p]
        if new:
            link[new] = copy
            return new, count
        return copy, count

    i = 0
    while i < N:
        v = A[i]
        j = i
        while j < N and A[j] == v:
            j += 1
        m = j - i
        i = j
        if m < v:
            last = 1
            continue
        last, count = extend(last, v, count)
        if m > v:  # ここで切って、次の文字列もこの文字から始める
            last, count = extend(1, v, count)
    print(sum([length[v] - length[link[v]] for v in range(2, count)]))


main()
```

計算量：O(9 N)

## 間違えやすいところ

- 長すぎるかたまりは、前の文字列の最後と、次の文字列の最初の、両方に入ります。

## 覚えておきたいこと

「値だけで決まる形」は**1文字に直す**。違う部分文字列の個数は、接尾辞オートマトン。
