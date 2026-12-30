# ABC285 F - Substring of Sorted String

[問題ページ](https://atcoder.jp/contests/abc285/tasks/abc285_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：文字ごとの個数を、大きな整数1つにまとめる**

## 問題の要約

文字列 S に対して、「x 文字目を c に変える」と、「S の l〜r 文字目が、S 全体を小さい順に並べた文字列の一部分（続いた部分）になっているか答える」を Q 回行ってください。

- N, Q ≤ 10^5

## 考え方

S の l〜r 文字目が、並べた文字列の一部分になる条件は、次の2つです。

1. l〜r が**小さい順**に並んでいる
2. l 文字目を a、r 文字目を b とすると、a と b の**間の文字**（両端は除く）は、S 全体にあるものが全部 l〜r に入っている

### 1 の判定

「i 文字目より i+1 文字目の方が小さい」場所に印を付け、l〜r−1 の中の印の個数が 0 かを調べます。

### 2 の判定

文字ごとの個数を、区間で数えます。文字は26種類あるので、26個の BIT を使えばよいですが、Python では遅くなります。

そこで、「個数」を **20ビットずつ並べた1つの大きな整数**にします。文字 c が1個なら `1 << (20 × c)` です。大きな整数の足し算1回で、26種類をまとめて足せるので、BIT は1つで済みます。印の個数も、27種類目として同じ整数に入れます。

## 小さい例で確認

入力
```text
5
abbca
3
2 3 5
1 5 c
2 1 5
```

出力
```text
No
Yes
```

1つ目の bca は、並べた文字列 aabbc に入っていません。5文字目を c に変えると、全体の abbcc は並べた文字列と同じです。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    N = int(data[0])
    S = [0] + [ord(c) - 97 for c in data[1]] + [26]  # 両端は特別な値
    S[0] = -1
    SHIFT = 20
    one = [1 << (SHIFT * c) for c in range(27)]
    MARK = one[26]  # 「次の文字の方が小さい」印
    mask = (1 << SHIFT) - 1

    value = [0] * (N + 1)
    for i in range(1, N + 1):
        value[i] = one[S[i]] + (MARK if S[i] > S[i + 1] else 0)
    tree = [0] * (N + 1)
    for i in range(1, N + 1):  # BIT を作る
        tree[i] += value[i]
        j = i + (i & -i)
        if j <= N:
            tree[j] += tree[i]
    total = sum(value)

    def update(i):  # i 番目の値を計算し直す
        nonlocal total
        new = one[S[i]] + (MARK if S[i] > S[i + 1] else 0)
        d = new - value[i]
        value[i] = new
        total += d
        while i <= N:
            tree[i] += d
            i += i & -i

    def prefix(i):
        s = 0
        while i > 0:
            s += tree[i]
            i &= i - 1
        return s

    out = []
    pos = 3
    for _ in range(int(data[2])):
        if data[pos] == "1":
            x = int(data[pos + 1])
            S[x] = ord(data[pos + 2]) - 97
            update(x)
            if x > 1:
                update(x - 1)
        else:
            l, r = int(data[pos + 1]), int(data[pos + 2])
            before = prefix(l - 1)
            marks = (prefix(r - 1) - before) >> (SHIFT * 26)
            ok = marks == 0
            a, b = S[l], S[r]
            if ok and b - a >= 2:
                middle = (one[b] - 1) ^ (one[a + 1] - 1)  # a+1 〜 b-1 の文字の部分
                ok = (prefix(r) - before) & middle == total & middle
            out.append("Yes" if ok else "No")
        pos += 3
    print("\n".join(out))


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 両端の文字 a と b は、全部入っていなくてもよいです。

## 覚えておきたいこと

小さな数をたくさん数えるときは、**大きな整数1つに詰め込む**と、まとめて足せる。
