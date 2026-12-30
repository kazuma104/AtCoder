# ABC236 E - Average and Median

[問題ページ](https://atcoder.jp/contests/abc236/tasks/abc236_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：答えを決めて、得点に変える**

## 問題の要約

N 枚のカードから、隣り合う2枚の少なくとも片方は選ぶように、何枚か選びます。選んだ数の「平均の最大」と「中央値の最大」を求めてください。

- N ≤ 10^5

## 考え方

どちらも、答えを **x と決めて「x 以上にできるか」**を考える二分探索です。

### 平均

平均が x 以上 ⇔ `(A_i − x)` の合計が 0 以上

### 中央値

中央値が x 以上 ⇔ x 以上の数が、x 未満の数より**多い**。つまり、x 以上なら +1、未満なら −1 として、合計が 1 以上

どちらも、「得点の合計を最大にする選び方」が分かればよいです。これは簡単な DP です。

- `take` = 今のカードを選んだときの最大
- `skip` = 今のカードを選ばないときの最大（前は必ず選んでいる）

```
新しい take = max(take, skip) + 得点
新しい skip = take
```

平均は小数で40回ほど、中央値は A の値の中から二分探索します。

## 小さい例で確認

入力
```text
3
1 5 1
```

出力
```text
5.0
5
```

真ん中だけを選べます。

## コード

```python
def main():
    N = int(input())
    A = list(map(int, input().split()))

    def best(points):
        take = skip = 0
        for p in points:
            take, skip = (take if take > skip else skip) + p, take
        return max(take, skip)

    ok, ng = 0.0, 10.0**9 + 1
    for _ in range(45):
        x = (ok + ng) / 2
        if best([a - x for a in A]) >= 0:
            ok = x
        else:
            ng = x
    print(ok)

    values = sorted(set(A))
    ok, ng = 0, len(values)
    while ng - ok > 1:
        middle = (ok + ng) // 2
        x = values[middle]
        if best([1 if a >= x else -1 for a in A]) > 0:
            ok = middle
        else:
            ng = middle
    print(values[ok])


main()
```

計算量：O(N × 二分探索の回数)

## 間違えやすいところ

- 中央値は小さい方から「N÷2 の切り上げ」番目なので、x 以上の方が**多く**なければなりません（同数ではだめ）。

## 覚えておきたいこと

平均や中央値の最大化は、**x を決めて、A−x や ±1 の合計**に変える。
