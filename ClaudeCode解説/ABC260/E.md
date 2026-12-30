# ABC260 E - At Least One

[問題ページ](https://atcoder.jp/contests/abc260/tasks/abc260_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：左端ごとに、必要な右端を求める**

## 問題の要約

N 組の (A_i, B_i) があります。1〜M の連続した部分で、全部の i について A_i か B_i の少なくとも一方を含むものが「良い数列」です。長さ 1〜M のそれぞれについて、良い数列の個数を求めてください。

- N, M ≤ 2×10^5

## 考え方

左端 l を決めると、右端 r を大きくするほど条件を満たしやすくなります。条件を満たす最小の r を R(l) とすると、r = R(l), R(l)+1, …, M が全部良い数列です。長さは `R(l) − l + 1` から `M − l + 1` までなので、この範囲に 1 を足します（**いもす法**）。

l を大きくすると、R(l) は小さくなりません。だから、**しゃくとり法**が使えます。

- 数 x ごとに、x を持つ組の番号のリストを作る
- 今の範囲に入っている回数を組ごとに数え、1回以上の組の個数 `covered` を持つ
- r を増やすと追加、l を増やすと削除

## 小さい例で確認

入力
```text
2 4
1 3
2 4
```

出力
```text
0 3 2 1
```

長さ2の [1,2], [2,3], [3,4] は全部、両方の組から1つ以上含みます。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    where = [[] for _ in range(M + 1)]
    for i in range(N):
        where[data[2 + 2 * i]].append(i)
        where[data[3 + 2 * i]].append(i)
    times = [0] * N
    covered = 0
    diff = [0] * (M + 2)
    r = 0  # l 〜 r を含んでいる
    for l in range(1, M + 1):
        while r < M and covered < N:
            r += 1
            for i in where[r]:
                if times[i] == 0:
                    covered += 1
                times[i] += 1
        if covered < N:
            break
        diff[r - l + 1] += 1
        diff[M - l + 2] -= 1
        for i in where[l]:  # l を外す
            times[i] -= 1
            if times[i] == 0:
                covered -= 1
    ans = []
    now = 0
    for k in range(1, M + 1):
        now += diff[k]
        ans.append(now)
    print(*ans)


main()
```

計算量：O(N + M)

## 間違えやすいところ

- r を M まで増やしても足りないときは、それより大きい l でも無理です。

## 覚えておきたいこと

「左端ごとに最小の右端」は**しゃくとり法**。長さごとの個数は**いもす法**でまとめて足す。
