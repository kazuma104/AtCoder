# ABC363 C - Avoid K Palindrome 2

[問題ページ](https://atcoder.jp/contests/abc363/tasks/abc363_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1文字ずつ並べて、回文ができたらやめる**

## 問題の要約

文字列 S の文字を並べ替えてできる文字列（同じものは1つと数える）のうち、長さ K の回文を含まないものは何個ですか。

- N ≤ 10

## 考え方

並べ替えは多くても `10! ` = 約363万通りなので、全部作れます。

**種類ごとの残りの個数**を持ち、1文字ずつ加えていきます。同じ文字は1回しか選ばないので、同じ文字列が2回できることはありません。

加えるたびに、最後の K 文字が回文かどうか調べ、回文ならそこでやめます。

先頭の文字だけは、工夫ができます。**個数が同じ文字同士**は、入れかえても条件が変わらないので、1つだけ計算して、結果を使い回します。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 2
aab
```

出力
```text
1
```

aab, aba, baa のうち、aba だけです。

## コード

```python
def main():
    N, K = map(int, input().split())
    S = input()
    letters = sorted(set(S))
    rest = [S.count(c) for c in letters]
    M = len(letters)
    word = [0] * N
    half = K // 2

    def dfs(n):  # n 文字決めたところ
        if n >= K:
            for i in range(half):
                if word[n - K + i] != word[n - 1 - i]:
                    break
            else:
                return 0  # 最後の K 文字が回文
        if n == N:
            return 1
        total = 0
        for c in range(M):
            if rest[c]:
                rest[c] -= 1
                word[n] = c
                total += dfs(n + 1)
                rest[c] += 1
        return total

    memo = {}  # 先頭の文字の個数 -> 結果
    ans = 0
    for c in range(M):
        x = rest[c]
        if x not in memo:
            rest[c] -= 1
            word[0] = c
            memo[x] = dfs(1)
            rest[c] += 1
        ans += memo[x]
    print(ans)


main()
```

計算量：O(N! × K)

## 間違えやすいところ

- 同じ文字列を何度も数えないようにします。

## 覚えておきたいこと

並べ替えを重なりなしで作るには、**種類ごとの残りの個数**を持つ。
