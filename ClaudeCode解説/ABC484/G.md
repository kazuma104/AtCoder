# ABC484 G - Wildcard Construction

[問題ページ](https://atcoder.jp/contests/abc484/tasks/abc484_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：「今どこまで合っているか」の集まりを状態にする**

## 問題の要約

`0`, `1`, `?` からなる文字列 S, X, Y があります。X と Y を、Y が 2 回続かないように並べてつなげ、`?` を 0 か 1 に変えてできる文字列を「良い文字列」とします。S の `?` を変えてできる良い文字列の個数を、998244353 で割った余りで求めてください。

- |S| ≤ 2000、|X|, |Y| ≤ 8

## 考え方

### 二重に数えない工夫

同じ文字列が、いくつかの並べ方で作れることがあります。並べ方を数えると、二重に数えてしまいます。

そこで、文字列を 1 文字ずつ作りながら、「ありえる進み具合」を**全部まとめて持ちます**。進み具合は、

- X の i 文字目まで合っている（i = 0 〜 |X| − 1）
- Y の j 文字目まで合っている（j = 0 〜 |Y| − 1）

の、合わせて 16 個以下です。どれがありえるかを、16 個のビットで表して、1つの**状態**とします。

### 状態の移り方

次の文字を c とすると、それぞれの進み具合は、次の文字が c（か `?`）と合うときだけ、1 進みます。

- X が最後まで進んだら：次は「X の 0 文字目」か「Y の 0 文字目」
- Y が最後まで進んだら：次は「X の 0 文字目」だけ

文字列が決まれば、状態の移り方は 1 通りなので、二重に数えることはありません。最後に、「X の 0 文字目」がありえる状態（区切りがちょうど終わっている）の個数を合計します。

### 計算

最初の状態から行ける状態だけを、先に全部求めます。その後、S の長さだけ、状態ごとの個数を numpy で移します。

## 小さい例で確認

入力
```text
??
0
1
```

出力
```text
3
```

11 は Y が 2 回続くのでだめです。

## コード

```python
import sys
import numpy as np

MOD = 998244353
S, X, Y = sys.stdin.read().split()
n, m = len(X), len(Y)
# ビット 0 〜 n-1 が X の進み具合、n 〜 n+m-1 が Y の進み具合
target = [0] * (n + m)
for i in range(n):
    target[i] = 1 << (i + 1) if i + 1 < n else 1 | 1 << n
for j in range(m):
    target[n + j] = 1 << (n + j + 1) if j + 1 < m else 1

word = X + Y
number = {1 | 1 << n: 0}
states = [1 | 1 << n]
go = [[], []]
for s in states:
    for c in "01":
        t = 0
        for i in range(n + m):
            if s >> i & 1 and (word[i] == c or word[i] == "?"):
                t |= target[i]
        if t not in number:
            number[t] = len(states)
            states.append(t)
        go[int(c)].append(number[t])
go = [np.array(g) for g in go]
size = len(states)
dp = np.zeros(size, dtype=np.int64)
dp[0] = 1
for c in S:
    new = np.zeros(size)
    if c != "1":
        new += np.bincount(go[0], dp, size)
    if c != "0":
        new += np.bincount(go[1], dp, size)
    dp = new.astype(np.int64) % MOD
print(sum(int(x) for x, s in zip(dp, states) if s & 1) % MOD)
```

計算量：O(|S| × 状態の個数)

## 間違えやすいところ

- 並べ方ではなく、できる文字列の個数を数えます。

## 覚えておきたいこと

作り方が何通りもある文字列を数えるときは、**「ありえる進み具合の集まり」を状態**にする（決定性オートマトン）。
