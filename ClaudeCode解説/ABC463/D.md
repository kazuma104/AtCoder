# ABC463 D - Maximize the Gap

[問題ページ](https://atcoder.jp/contests/abc463/tasks/abc463_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：間の長さを決めて、終わりの早い順に選ぶ**

## 問題の要約

数直線上の N 個の区間から、どの2つも重ならない（はしが触れるのもだめ）ように K 個を選びます。選んだ区間同士の距離の最小を、できるだけ大きくしてください（選べなければ −1）。

- N ≤ 2×10^5

## 考え方

「どの距離も d 以上で、K 個選べるか」を考えます。d が小さいほど簡単なので、**二分探索**で一番大きい d を求めます。

### d を決めたとき

できるだけ多く選ぶには、**右はしが小さい順**に見て、「左はしが、最後に選んだ区間の右はし + d 以上」なら選びます。右はしが早いものを選べば、残りの場所が広くなるので、これが最善です。

重ならないためには、距離が 1 以上でなければなりません（はしは整数）。d = 1 でも選べなければ −1 です。

## 小さい例で確認

入力
```text
4 2
0 3
2 5
7 8
4 9
```

出力
```text
4
```

[0, 3] と [7, 8] の距離は 4 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, K = data[0], data[1]
    lines = sorted(zip(data[3::2], data[2::2]))  # (右はし、左はし)
    L = [l for r, l in lines]
    R = [r for r, l in lines]

    def possible(d):
        limit = -1
        count = 0
        for l, r in zip(L, R):
            if l >= limit:
                count += 1
                limit = r + d
        return count >= K

    if not possible(1):
        print(-1)
        return
    low, high = 1, 10**9 + 1
    while high - low > 1:
        d = (low + high) // 2
        if possible(d):
            low = d
        else:
            high = d
    print(low)


main()
```

計算量：O(N log N + N log(座標の最大))

## 間違えやすいところ

- 区間は、はしの点も入ります。距離 0 は「重なっている」です。

## 覚えておきたいこと

「最小の距離を最大に」は**二分探索**。区間をたくさん選ぶのは、**右はしの早い順**。
