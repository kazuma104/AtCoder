# ABC346 F - SSttrriinngg in StringString

[問題ページ](https://atcoder.jp/contests/abc346/tasks/abc346_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：k を二分探索。文字の個数で一気に進む**

## 問題の要約

文字列 S を N 回繰り返した文字列があります。T の文字を、1文字ずつ k 回繰り返した文字列（abc で k = 2 なら aabbcc）が、その部分列（いくつか取り除いてできる列）になる、最大の k を求めてください。

- N ≤ 10^12、|S|, |T| ≤ 10^5

## 考え方

k が小さい方が作りやすいので、**k を二分探索**します。k の上限は `N × |S| ÷ |T|` です。

### k を決めたときの判定

T の文字を順に、前から**できるだけ早い場所**で取っていきます。「文字 c を、今の場所から k 個取った後の場所」が、すぐに分かればよいです。

S の中の文字 c の個数を `m` とします（0 なら作れない）。今、S の先頭から p 文字まで使ったところだとすると、その中に c は `before[c][p]` 個あります。取った後の c の個数は、S の先頭から数えて `before[c][p] + k` 個目になります。

```
（S を何周するか, 最後の周の中で何個目か） = (before[c][p] + k − 1) を m で割った商と余り
```

最後の周の中の場所は、「S の中の c の場所の一覧」ですぐに分かります。

T の1文字につき O(1) なので、判定は O(|T|)、全体で O(|T| × log(答え)) です。

`before` は、26文字 × |S| の表を作ります。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3
abc
ab
```

出力
```text
2
```

abcabcabc から aabb が作れます。

## コード

```python
def main():
    N = int(input())
    S = input()
    T = input()
    L = len(S)
    places = {}
    before = {}
    for c in set(T):
        if c not in S:
            print(0)
            return
        row = [0] * (L + 1)
        where = []
        for i, x in enumerate(S):
            row[i] = len(where)
            if x == c:
                where.append(i + 1)
        row[L] = len(where)
        places[c] = where
        before[c] = row
    letters = [(before[c], places[c], len(places[c])) for c in T]

    def possible(k):
        turn = 0  # 終わった周の数
        p = 0  # 今の周で使った文字数
        for row, where, m in letters:
            q, r = divmod(row[p] + k - 1, m)
            turn += q
            p = where[r]
        return turn < N

    low, high = 0, N * L // len(T) + 1
    while high - low > 1:
        k = (low + high) // 2
        if possible(k):
            low = k
        else:
            high = k
    print(low)


main()
```

計算量：O(26 |S| + |T| log(N|S|))

## 間違えやすいところ

- T の文字が S にないときは、答えは 0 です。

## 覚えておきたいこと

同じ文字を k 個取るときは、**何周分かと余り**に分けて、一気に進む。
