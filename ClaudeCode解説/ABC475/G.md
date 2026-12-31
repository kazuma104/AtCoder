# ABC475 G - Has Many Divisors

[問題ページ](https://atcoder.jp/contests/abc475/tasks/abc475_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：D の素数を1つ選び、指数を制限する**

## 問題の要約

N 以下で、D の倍数でない正の整数のうち、約数の個数が最も多いものを1つ求めてください（テストケースは 10 個まで）。

- N ≤ 10^18

## 考え方

### 倍数でないとは

`D = p^e × …` とします。n が D の倍数でないのは、D のどれか1つの素数 p について、n の p の指数が **e − 1 以下**のときです。

だから、D の素数 p を1つずつ選び、「p の指数は e − 1 以下」という条件で、約数の個数が最も多い n を探します。その中の最大が答えです。

### 大きい素数

約数を多くするには、小さい素数を使います。10^18 以下では、59 以下の素数だけで十分です。D が 59 より大きい素数を持てば、59 以下の素数だけで作った一番よい n は、D の倍数ではないので、制限なしで探せます。

### 探し方

約数の個数は `（指数 + 1）` の積です。小さい素数ほど指数を大きくする方が、n が小さくて済みます。だから、指数は「2, 3, 5, … の順に**増えない**」ものだけを調べます。ただし、制限で小さくなった p の指数は、後の素数の上限にはしません。

これで、調べる個数は数万個くらいになり、**深さ優先探索**で全部調べられます。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2
10 2
6 5
```

出力
```text
9
6
```

1つ目は奇数だけで、9 の約数が 3 個で最大です。2つ目は、6 の約数が 4 個です。

## コード

```python
import sys

PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59]


def search(N, special, limit):  # special 番目の素数の指数は limit 以下
    best = 0
    number = 1
    stack = [(1, 1, 0, 60)]  # n、約数の個数、次の素数、指数の上限
    while stack:
        n, count, k, top = stack.pop()
        if count > best:
            best, number = count, n
        if k == len(PRIMES):
            continue
        p = PRIMES[k]
        if k == special:
            for e in range(min(top, limit) + 1):
                if n > N:
                    break
                stack.append((n, count * (e + 1), k + 1, top if e == limit else e))
                n *= p
        else:
            for e in range(1, top + 1):  # 指数 0 なら、後も全部 0
                n *= p
                if n > N:
                    break
                stack.append((n, count * (e + 1), k + 1, e))
    return best, number


def main():
    data = list(map(int, sys.stdin.read().split()))
    for i in range(1, len(data), 2):
        N, D = data[i], data[i + 1]
        best = (0, 0)
        for k, p in enumerate(PRIMES):
            e = 0
            while D % p == 0:
                D //= p
                e += 1
            if e:
                best = max(best, search(N, k, e - 1))
        if D > 1:
            best = max(best, search(N, -1, 0))
        print(best[1])


main()
```

計算量：O(テストケース × D の素数の個数 × 数万)

## 間違えやすいところ

- 指数が 0 の素数の後は、もっと大きい素数も使いません。ただし、制限で 0 になった素数は別です。

## 覚えておきたいこと

「約数の多い数」は、**小さい素数ほど指数が大きい**ものだけを探索。「倍数でない」は、素数1つの指数の制限に分ける。
