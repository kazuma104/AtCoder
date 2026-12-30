# ABC450 E - Fibonacci String

[問題ページ](https://atcoder.jp/contests/abc450/tasks/abc450_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前の文字列が、いつも先頭にある**

## 問題の要約

`S_1 = X、S_2 = Y、S_i = S_{i−1} + S_{i−2}`（文字列の連結）とします。`S_{10^18}` の L〜R 文字目に、文字 C が何個あるかを、Q 回答えてください。

- X, Y の長さは 10^4 以下、Q ≤ 10^5、R ≤ 10^18

## 考え方

S_i の先頭は、いつも S_{i−1} です。だから、i が 2 以上なら、先頭の部分はずっと変わりません。長さが 10^18 以上になる最初の S_i（90 番目くらい）を考えれば十分です。

「先頭から n 文字の中の C の個数」が分かれば、`（R 文字まで） − （L − 1 文字まで）` で答えが出ます。

### 先頭から n 文字

`S_i = S_{i−1} + S_{i−2}` なので、

- n が `S_{i−1}` の長さ以下なら、S_{i−1} の中を調べる
- それより長いなら、`S_{i−1}` の C の個数を全部足し、残りを S_{i−2} の中で調べる

長さと、文字ごとの個数は、フィボナッチ数列のように先に計算しておきます。S_1 か S_2 まで来たら、文字ごとの累積和で答えます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
ab
a
2
1 5 a
2 4 b
```

出力
```text
4
1
```

S_3 = aab、S_4 = aaba、S_5 = aabaaab です。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    base = [None, data[0], data[1]]
    # start[i][c][n] = base[i] の先頭 n 文字の中の、文字 c の個数
    start = [None]
    for s in base[1:]:
        table = []
        for c in "abcdefghijklmnopqrstuvwxyz":
            t = [0]
            for x in s:
                t.append(t[-1] + (x == c))
            table.append(t)
        start.append(table)
    length = [0, len(base[1]), len(base[2])]
    count = [[0, start[1][c][-1], start[2][c][-1]] for c in range(26)]
    while length[-1] < 10**18:
        length.append(length[-1] + length[-2])
        for c in range(26):
            count[c].append(count[c][-1] + count[c][-2])
    top = len(length) - 1

    def ask(n, c):
        total = 0
        cnt = count[c]
        i = top
        while i > 2:
            if n > length[i - 1]:
                total += cnt[i - 1]
                n -= length[i - 1]
                i -= 2
            else:
                i -= 1
        return total + start[i][c][n]

    out = []
    for q in range(3, len(data), 3):
        l, r, c = int(data[q]), int(data[q + 1]), ord(data[q + 2]) - 97
        out.append(ask(r, c) - ask(l - 1, c))
    print("\n".join(map(str, out)))


main()
```

計算量：O(26 (|X| + |Y|) + Q log R)

## 間違えやすいところ

- 順番は「S_{i−1} が前」です。逆にすると、先頭が変わってしまいます。

## 覚えておきたいこと

フィボナッチのような文字列は、**長さを使って、どちらの部分に入るかをたどる**。
