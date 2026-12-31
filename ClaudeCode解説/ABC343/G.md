# ABC343 G - Compress Strings

[問題ページ](https://atcoder.jp/contests/abc343/tasks/abc343_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：重なる長さを求めて、つなぐ順番のビット DP**

## 問題の要約

N 個の文字列を全部、部分文字列として含む文字列の、最短の長さを求めてください。

- N ≤ 20、長さの合計 ≤ 2×10^5

## 考え方

### 含まれるものを捨てる

ほかの文字列の中に含まれている文字列は、考えなくてよいです。先に取り除きます（同じものは1つだけ残す）。

### つなぐ順番

残った文字列を、ある順番でつなぎます。隣り合う2つ S, T は、「S の後ろと T の前が一致する最大の長さ」だけ重ねられます。これを `over[S][T]` とします。

`dp[使った集合][最後の文字列]` = 重なりの合計の最大、として、ビット DP で計算します。答えは `（長さの合計） − （重なりの合計の最大）` です。

### 重なりの長さ

`over[S][T]` は、`T + "#" + S` という文字列の **KMP 法の失敗関数**（先頭と末尾が一致する最大の長さ）の、最後の値です。

T ごとに失敗関数を1回だけ作り、それを使って S を最後まで読めば、最後に一致している長さが答えです。全部で O(N × 長さの合計) です。

S を最後まで読む代わりに、S の最後の `|T|` 文字だけを読めば十分です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3
snuke
kensho
uk
```

出力
```text
9
```

uk は snuke に含まれます。snu(ke)nsho で 9 文字です。

## コード

```python
def main():
    N = int(input())
    words = sorted({input().strip() for _ in range(N)}, key=len, reverse=True)
    S = []
    for w in words:
        if not any(w in s for s in S):
            S.append(w)
    n = len(S)
    over = [[0] * n for _ in range(n)]
    for j, t in enumerate(S):
        m = len(t)
        fail = [0] * (m + 1)
        k = 0
        for i in range(1, m):
            while k and t[i] != t[k]:
                k = fail[k]
            if t[i] == t[k]:
                k += 1
            fail[i + 1] = k
        for i, s in enumerate(S):
            if i == j:
                continue
            k = 0
            for p in range(max(0, len(s) - m + 1), len(s)):
                c = s[p]
                while k and t[k] != c:
                    k = fail[k]
                if t[k] == c:
                    k += 1
            over[i][j] = k
    full = 1 << n
    dp = [-1] * (full * n)  # dp[集合 * n + 最後]
    for i in range(n):
        dp[(1 << i) * n + i] = 0
    for s in range(1, full):
        for i in range(n):
            x = dp[s * n + i]
            if x < 0:
                continue
            row = over[i]
            for j in range(n):
                if not s >> j & 1:
                    k = (s | 1 << j) * n + j
                    if x + row[j] > dp[k]:
                        dp[k] = x + row[j]
    print(sum(map(len, S)) - max(dp[(full - 1) * n:]))


main()
```

計算量：O(N × 長さの合計 + 2^N N²)

## 間違えやすいところ

- 含まれる文字列を残したままだと、重なりの計算が正しくなりません。

## 覚えておきたいこと

「全部を含む最短の文字列」は、**重なりを最大にする順番**のビット DP。
