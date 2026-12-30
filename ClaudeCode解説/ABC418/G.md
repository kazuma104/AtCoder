# ABC418 G - Binary Operation

[問題ページ](https://atcoder.jp/contests/abc418/tasks/abc418_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：小さい例から、決まりを自動で作る**

## 問題の要約

0 と 1 の文字列の隣り合う2文字を、決まった表（00→A, 01→B, 10→C, 11→D）で1文字に置きかえる操作をくり返します。最後に 1 にできる部分文字列について、一番長いものの長さと、個数を求めてください。16 通りの (A, B, C, D) の全部について答えます。

- N ≤ 2×10^5

## 考え方

16 通りの表のそれぞれについて、「1 にできる文字列」の決まりを手で見つけるのは大変です。そこで、**決まりをプログラムに見つけさせます**。

### 前から1文字ずつ読む機械

「1 にできるか」を、文字列を左から1文字ずつ読んで判定する、小さな機械（**オートマトン**）があると考えます。機械は、いくつかの「状態」を持ち、文字を読むたびに状態が移ります。

2つの文字列 u, v について、「後ろにどんな文字列 w を付けても、uw と vw の判定が同じ」なら、u と v は同じ状態と考えてよいです。

### 状態を見つける

長さ 9 以下の全部の文字列について、1 にできるかを、区間の DP で求めておきます（真ん中のどこで2つに分けるかを試す）。

そして、短い文字列 u ごとに、「後ろに長さ 5 以下の全部の文字列を付けたときの判定の列」を作ります。この列が同じ文字列を、同じ状態とします。調べると、どの表でも、状態は **7 個以下**でした（長い文字列でも正しいことは、長さ 13 までの全部の文字列で確かめています）。

### 数える

機械ができたら、T を左から読みながら、「今、状態 q にいる始まりの場所の個数」と「その中で一番左の始まり」を持ちます。1文字ごとに、状態の数だけの計算で進められます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
1
1
```

出力
```text
1 1
1 1
1 1
1 1
1 1
1 1
1 1
1 1
1 1
1 1
1 1
1 1
1 1
1 1
1 1
1 1
```

1文字だけなら、表に関係なく 1 です。

## コード

```python
def main():
    N = int(input())
    T = [int(c) for c in input()]
    SHORT, SUFFIX = 4, 5
    for q in range(16):
        op = [q >> 3 & 1, q >> 2 & 1, q >> 1 & 1, q & 1]
        # result[n][m] = 長さ n、2 進数で m の文字列から作れる文字の集合（1: 0 だけ、2: 1 だけ、3: 両方）
        result = [[0], [1, 2]]
        for n in range(2, SHORT + SUFFIX + 1):
            row = []
            for m in range(1 << n):
                can = 0
                for k in range(1, n):
                    left = result[k][m >> (n - k)]
                    right = result[n - k][m & (1 << (n - k)) - 1]
                    for x in range(2):
                        for y in range(2):
                            if left >> x & 1 and right >> y & 1:
                                can |= 1 << op[2 * x + y]
                row.append(can)
            result.append(row)

        def signature(n, m):  # 後ろに何を付けたら 1 にできるかの列
            return tuple(
                result[n + k][m << k | w] >> 1 & 1
                for k in range(SUFFIX + 1)
                for w in range(1 << k)
            )

        # 状態を、空の文字列から順に見つける
        words = [(0, 0)]
        number = {signature(0, 0): 0}
        go = []
        for n, m in words:
            for c in range(2):
                s = signature(n + 1, 2 * m + c)
                if s not in number:
                    number[s] = len(words)
                    words.append((n + 1, 2 * m + c))
                go.append(number[s])
        good = [result[n][m] >> 1 & 1 for n, m in words]
        size = len(words)
        # T を読む
        count = [0] * size
        first = [N] * size  # その状態にいる、一番左の始まり
        longest = -1
        total = 0
        for i in range(N):
            count[0] += 1
            if first[0] > i:
                first[0] = i
            new_count = [0] * size
            new_first = [N] * size
            c = T[i]
            for s in range(size):
                if count[s]:
                    t = go[2 * s + c]
                    new_count[t] += count[s]
                    if first[s] < new_first[t]:
                        new_first[t] = first[s]
            count, first = new_count, new_first
            for s in range(size):
                if good[s] and count[s]:
                    total += count[s]
                    if i + 1 - first[s] > longest:
                        longest = i + 1 - first[s]
        print(longest, total)


main()
```

計算量：O(16 × 7 × N)

## 間違えやすいところ

- 操作の順番で結果が変わる表もあるので、「作れる文字の集合」で考えます。

## 覚えておきたいこと

決まりが分からない判定は、**小さい例を全部調べて、同じふるまいのものをまとめる**と、オートマトンが作れる。
