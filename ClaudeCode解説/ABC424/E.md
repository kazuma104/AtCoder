# ABC424 E - Cut in Half

[問題ページ](https://atcoder.jp/contests/abc424/tasks/abc424_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じ長さの棒をまとめて半分にする**

## 問題の要約

N 本の棒があります。「一番長い棒を半分に切る」ことを K 回くり返した後、X 番目に長い棒の長さを求めてください（N の合計は 10^5 以下）。

- K ≤ 10^9

## 考え方

K が大きいので、1本ずつは切れません。`(長さ, 本数)` の**まとまり**で持ちます。

最初の1本を何回も切っていくと、同じ長さの棒が 2, 4, 8, … 本とできます。一番長いまとまり (L, c) について、

- 残りの回数が c 以上：全部を切って `(L/2, 2c)` にする。回数は c 減る
- c より少ない：残りの回数の分だけ切って終わり

さらに、今の一番長い棒を m とすると、**長さが m/2 より長い棒は、どれも、半分にしたもの（m/2 以下）より先に切られます**。だから、1回ずつ一番長いものを探さなくても、「m/2 より長いまとまりを全部切る」ことを、まとめて1回で行えます。

まとめて行うたびに、m は半分以下になり、必要な回数は2倍くらいに増えていくので、くり返しは 60 回くらいまでです。残りの回数が足りなくなったら、最後だけ、長い順に並べて切ります。

2 で割るだけなので、小数でも誤差は出ません。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2
2 3 2
10 6
1 1000000000 1
1000000000
```

出力
```text
3.0
1.862645149230957
```

1つ目は、10 → 5, 5、6 → 3, 3、5 → 2.5, 2.5 と切るので、5, 3, 3, 2.5, 2.5 で、2 番目は 3 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N, K, X = data[p:p + 3]
        A = [float(a) for a in data[p + 3:p + 3 + N]]  # まとまりの長さ
        C = [1] * N  # まとまりの本数
        p += 3 + N
        while True:
            half = max(A) / 2
            need = 0
            for i in range(N):
                if A[i] > half:
                    need += C[i]
            if need > K:
                break
            K -= need
            for i in range(N):
                if A[i] > half:
                    A[i] /= 2
                    C[i] *= 2
        last = []
        for a, c in sorted(zip(A, C), reverse=True):
            k = min(c, K)  # このまとまりから、あと k 本切る
            K -= k
            last.append((a, c - k))
            last.append((a / 2, 2 * k))
        last.sort(reverse=True)
        for a, c in last:
            X -= c
            if X <= 0:
                out.append(a)
                break
    print("\n".join(map(str, out)))


main()
```

計算量：O(N (log N + log K))

## 間違えやすいところ

- 同じ長さのまとまりがいくつもあっても、別々に切って問題ありません。

## 覚えておきたいこと

同じことを何億回も行うときは、**同じものをまとめて、2倍ずつ**進める。
