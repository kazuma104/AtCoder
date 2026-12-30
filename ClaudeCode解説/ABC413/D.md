# ABC413 D - Make Geometric Sequence

[問題ページ](https://atcoder.jp/contests/abc413/tasks/abc413_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：絶対値の小さい順に並べて確かめる**

## 問題の要約

数列 A を並べ替えて、等比数列にできるか判定してください（A_i は 0 でない。N の合計は 2×10^5 以下）。

## 考え方

等比数列では、絶対値はだんだん大きくなるか、だんだん小さくなるか、ずっと同じです。逆に並べても等比数列なので、「だんだん大きくなる」と考えてよいです。

### 絶対値が全部同じとき

比は 1 か −1 です。

- 比が 1：全部同じ数
- 比が −1：プラスとマイナスが交互なので、個数の差が 1 以下

### そうでないとき

並べ方は、**絶対値の小さい順**に決まります。並べた列で、どの隣同士の比も、最初の比と同じか確かめます。割り算をすると誤差が出るので、

```
B[i] × B[1] = B[i + 1] × B[0]
```

のように、掛け算でくらべます。

## 小さい例で確認

入力
```text
3
5
1 8 2 4 16
5
-16 24 54 81 -36
7
90000 8100 -27000 729 -2430 -300000 1000000
```

出力
```text
Yes
No
Yes
```

1つ目は比が 2 の列です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        N = data[p]
        B = sorted(data[p + 1:p + 1 + N], key=abs)
        p += 1 + N
        if abs(B[0]) == abs(B[-1]):
            plus = sum(1 for b in B if b > 0)
            minus = N - plus
            ok = plus == 0 or minus == 0 or abs(plus - minus) <= 1
        else:
            ok = all(B[i] * B[1] == B[i + 1] * B[0] for i in range(N - 1))
        print("Yes" if ok else "No")


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 絶対値が全部同じときは、並べ方が決まらないので、個数で判断します。

## 覚えておきたいこと

等比数列の判定は、**絶対値で並べて、比を掛け算でくらべる**。
