# ABC310 Ex - Negative Cost

[問題ページ](https://atcoder.jp/contests/abc310/tasks/abc310_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：魔力の合計が 0 以下なら、順番は並べ替えられる**

## 問題の要約

技 i は、魔力を C_i 使い（マイナスなら増える）、魔物の体力を D_i 減らします。魔力は最初 0 で、足りない技は使えません。体力 H を 0 以下にする最小の回数を求めてください。

- N ≤ 300、H ≤ 10^18、|C_i| ≤ 300

## 考え方

### 順番を忘れる

使う技の **C の合計が 0 以下**なら、魔力の増える技を先に使えばよいので、必ず実行できます。だから、「k 個の技を、C の合計が 0 以下になるように選んで、D の合計を最大にする」問題になります。

また、魔力はむだにしてもよいので、技の C を（300 まで）大きく見積もってもかまいません。すると、「合計がちょうど 0」だけを考えればよくなります。

### 2倍ずつ増やす

`g_n[s]` = ちょうど n 個の技で、C の合計が s のときの、D の最大とします。

n 個を半分ずつに分けるとき、C の大きさが近いもの同士をペアにして分ければ、2つの合計の差は 600 以下にできます。だから、s は **−600〜600** の範囲だけを考えれば十分です。

```
g_{2n}[s] = max_t ( g_n[t] + g_n[s − t] )
```

を繰り返して、`g_1, g_2, g_4, g_8, …` を作ります。

### 答えを探す

`g_k[0] ≥ H` となる最小の k を求めます。k を大きい2のべき乗から順に足していき、「まだ H に届かない」なら採用します（二分探索と同じ）。最後に 1 を足したものが答えです。

（技を好きな順に並べて、合計がいつも −300〜300 に入るようにできるので、途中の区切りも範囲に収まります。）

## 小さい例で確認

入力
```text
2 48
3 20
-4 2
```

出力
```text
6
```

魔力を +4 する技を4回、3 使う技を2回で、8 + 40 = 48 です。5回では 46 までです。

## コード

```python
import numpy as np


def main():
    N, H = map(int, input().split())
    R = 600
    NEG = -4 * 10**18
    one = np.full(2 * R + 1, NEG, dtype=np.int64)  # one[s + R]
    for _ in range(N):
        c, d = map(int, input().split())
        # C を c 〜 300 のどれと考えてもよい
        one[c + R:301 + R] = np.maximum(one[c + R:301 + R], d)

    def combine(f, g):
        result = np.full(2 * R + 1, NEG, dtype=np.int64)
        for t in range(-R, R + 1):
            x = f[t + R]
            if x < 0:
                continue
            # s = t + u, |s| <= R, |u| <= R
            l, r = max(-R, -R - t), min(R, R - t)
            part = result[l + t + R:r + t + R + 1]
            np.maximum(part, g[l + R:r + R + 1] + x, out=part)
        result[result < 0] = NEG
        return np.minimum(result, H)

    powers = [one]
    while powers[-1][R] < H:
        powers.append(combine(powers[-1], powers[-1]))
    now = np.full(2 * R + 1, NEG, dtype=np.int64)  # 0 個の技
    now[R] = 0
    k = 0
    for j in range(len(powers) - 1, -1, -1):
        t = combine(now, powers[j])
        if t[R] < H:
            now = t
            k += 1 << j
    print(k + 1)


main()
```

計算量：O(1200² × log H)

## 間違えやすいところ

- 「使えない」ことを表すマイナスの数を足し合わせて、普通の値に見えてしまわないようにします。

## 覚えておきたいこと

とても多い回数の最大化は、**半分に分けても状態の範囲が小さいまま**なら、2倍ずつ増やせる。
