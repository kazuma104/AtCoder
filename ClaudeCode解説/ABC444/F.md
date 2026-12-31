# ABC444 F - Half and Median

[問題ページ](https://atcoder.jp/contests/abc444/tasks/abc444_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：「x 以上の棒」の個数を最大にする**

## 問題の要約

N 本の棒があり、「長さ 2 以上の棒を1本選んで半分（切り捨てと切り上げ）に切る」ことを、ちょうど M 回行います。最後の N + M 本（奇数）の長さの中央値の、最大を求めてください（N の合計は 10^5 以下）。

- A_i, M は大きい（M ≤ ΣA − N）

## 考え方

中央値が x 以上になるのは、「x 以上の棒が半分より多い」ときです。そこで、x を**二分探索**し、「M 回切った後の、x 以上の棒（**長い棒**）の個数の最大」を求めます。

### 切ったときの変化

- 長さ 2x 以上の棒：両方とも長い棒になる。長い棒が **1 増える**
- 長さ 2x − 1 の棒：x と x − 1 になる。**変わらない**
- 長さ x 〜 2x − 2 の棒：両方とも短くなる。**1 減る**
- 短い棒：**変わらない**

### 順番

1. まず、1 増える切り方を、できるだけ行う。M 回以内で終わらないなら、長い棒は `最初の個数 + M` 本
2. 残りの回数は、変わらない切り方に使う。長さ s の短い棒は、全部 1 になるまで `s − 1` 回使える。長さ 2x − 1 の棒は、まず 1 回と、できた x − 1 の棒の分で、`x − 1` 回使える
3. それでも余るなら、長い棒をあきらめる。長さ s の長い棒を1本あきらめると、`s − 1` 回使える。だから、**長い順**に、あきらめる本数を最小にする

### まとめて計算する

長さ A の棒を、1 増える切り方で切り続けると、`2^d` 本の、長さ `⌊A ÷ 2^d⌋` か、それより 1 長い棒になります（長い方は `A mod 2^d` 本）。1 長い方がちょうど 2x になるときだけ、もう1回切れて、x が2本になります。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2
2 1
4 3
1 4
9
```

出力
```text
2
2
```

2つ目は、9 → 4, 5 → 2, 2, 5 → 2, 2, 2, 3 と切り、あと1回で 3 → 1, 2 とすると、1, 2, 2, 2, 2 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []

    def possible(A, M, x):
        need = (len(A) + M + 1) // 2  # 必要な、長い棒の本数
        free = 0  # 変わらない切り方の回数
        longs = 0
        good = -len([a for a in A if a >= x])  # 1 増える切り方の回数
        pieces = []  # 長い棒の (長さ, 本数)
        for a in A:
            if a < x:
                free += a - 1
                continue
            d = (a // x).bit_length() - 1
            n = 1 << d
            v = a >> d
            more = a & n - 1  # 長さ v + 1 の本数
            if v + 1 == 2 * x:
                pieces.append((x, 2 * more))
                longs += more
            else:
                pieces.append((v + 1, more))
            pieces.append((v, n - more))
            longs += n
        good += longs
        if good >= M:
            return longs - good + M >= need
        if longs < need:
            return False
        for v, c in pieces:
            if v == 2 * x - 1:
                free += c * (x - 1)
        rest = M - good - free
        if rest <= 0:
            return True
        # 長い棒を、長い順にあきらめる
        lose = longs - need
        pieces.sort(reverse=True)
        for v, c in pieces:
            if v == 2 * x - 1:
                v = x  # 1 回切って、x になっている
                pieces.append((x, c))
                continue
            k = min(lose, c)
            rest -= k * (v - 1)
            lose -= k
            if rest <= 0:
                return True
            if lose == 0:
                return False
        return False

    for _ in range(data[0]):
        N, M = data[p], data[p + 1]
        A = data[p + 2:p + 2 + N]
        p += 2 + N
        low, high = 1, max(A) + 1
        while high - low > 1:
            x = (low + high) // 2
            if possible(A, M, x):
                low = x
            else:
                high = x
        out.append(low)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N log N log(最大の A))

## 間違えやすいところ

- ちょうど M 回切らなければなりません。切りすぎて、長い棒を減らすことがあります。

## 覚えておきたいこと

中央値の最大は、**二分探索 + 「x 以上の個数」**。操作を「増える・変わらない・減る」に分けて、よい順に使う。
