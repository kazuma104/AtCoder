# ABC455 G - Balanced Subarrays

[問題ページ](https://atcoder.jp/contests/abc455/tasks/abc455_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ハッシュが同じ2か所を数える。種類の決まった窓に分ける**

## 問題の要約

数列 A の連続部分列で、「出てくる整数が、どれも同じ回数」のものを、バランスの良い数列といいます。K 個の B_k について、「どの整数も B_k 回ずつ」のものの個数と、「B_k 種類の整数が出てくる」ものの個数を求めてください。

- N の合計 ≤ 2×10^5、K ≤ 10

## 考え方

どちらも、B を1つ決めて O(N) で数えます。

### 1. どの整数も B 回ずつ

「どの整数の回数も 0 か B」であればよいです。これを2つに分けます。

- どの整数の回数も B の倍数：左から数えた回数を B で割った余りが、はしの2か所で、全部の整数について同じ
- どの整数の回数も B 以下：**尺取り法**で、左はしの範囲が決まる

「全部の整数の、余りの組」は、**ハッシュ**（整数と余りの組ごとに決めた、大きい乱数の XOR）で1つの数にします。範囲の中の左はしのうち、ハッシュが同じものの個数を辞書で数えます。

### 2. ちょうど B 種類

右はしを動かしながら、「B 種類以下になる一番左の左はし」 x を持ちます。x が同じで、ちょうど B 種類である間は、出てくる整数の**集まり T も同じ**です。

集まり T が決まれば、使える左はしは、x から「次の集まりの x」の手前まで、使える右はしは、今の範囲だけです。これらは、違う集まりと重ならないので、全部で O(N) です。

集まり T の中で、バランスが良いのは、どの整数も `（長さ） ÷ B` 回のときです。整数ごとの乱数 h を使って、`G(p)` = 左から p 個の h の合計、`S` = T の h の合計とすると、

```
G(r) − G(l) = (r − l) ÷ B × S
⇔  B G(l) − l S = B G(r) − r S
```

だから、この値が同じ (l, r) を、辞書で数えます。計算は、2つの素数で割った余りを組にして行います。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
1
5 2
1 2 1 2 2
1 2
```

出力
```text
8 6
2 4
```

1 回ずつは、1 つだけの 5 個と (1,2), (2,1), (1,2) の 3 個です。2 回ずつは (2,2) と (1,2,1,2) です。

## コード

```python
import sys
import random


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    P1, P2 = 2147483647, 2147483629
    p = 1
    out = []
    noise = [random.getrandbits(61) for _ in range(200005)]
    h1 = [random.randrange(P1) for _ in range(200005)]
    h2 = [random.randrange(P2) for _ in range(200005)]

    def each(N, A, first, B):  # どの整数も B 回ずつ
        H = [0] * (N + 1)
        times = [0] * (N + 1)
        inside = [0] * (N + 1)  # 窓の中の回数
        count = {0: 1}
        left = 0
        x = 0
        ans = 0
        for r in range(N):
            v = A[r]
            t = times[v]
            if t > 0:
                x ^= noise[first[v] + t]
            t += 1
            if t == B:
                t = 0
            else:
                x ^= noise[first[v] + t]
            times[v] = t
            H[r + 1] = x
            inside[v] += 1
            while inside[v] > B:
                count[H[left]] -= 1
                inside[A[left]] -= 1
                left += 1
            c = count.get(x, 0)
            ans += c
            count[x] = c + 1
        return ans

    def kinds(N, A, B):  # ちょうど B 種類
        G1, G2 = [0] * (N + 1), [0] * (N + 1)
        for i in range(N):
            G1[i + 1] = (G1[i] + h1[A[i]]) % 2147483647
            G2[i + 1] = (G2[i] + h2[A[i]]) % 2147483629
        # start[r] = 右はしが r のときの、B 種類以下になる一番左の左はし
        inside = [0] * (N + 1)
        d = s1 = s2 = x = 0
        ans = 0
        r = 0
        while r < N:
            # 左はし x の集まりが続く、右はしの範囲を求める
            v = A[r]
            if inside[v] == 0:
                d += 1
                s1 += h1[v]
                s2 += h2[v]
            inside[v] += 1
            r += 1
            while d > B:
                u = A[x]
                inside[u] -= 1
                if inside[u] == 0:
                    d -= 1
                    s1 -= h1[u]
                    s2 -= h2[u]
                x += 1
            if d < B:
                continue
            begin = r
            while r < N and inside[A[r]] > 0:
                inside[A[r]] += 1
                r += 1
            # 右はしは begin 〜 r、左はしは x から、次の集まりの x の手前まで
            y = x
            if r < N:
                # 次の整数を入れるために、どれか 1 種類がなくなる所まで進める
                while True:
                    u = A[y]
                    inside[u] -= 1
                    y += 1
                    if inside[u] == 0:
                        break
                for i in range(x, y):
                    inside[A[i]] += 1
            else:
                y = N
            m1, m2 = s1 % P1, s2 % P2
            count = {}
            l = x
            for q in range(begin, r + 1):
                while l < y and l < q:
                    k = (B * G1[l] - l * m1) % 2147483647 << 31 | (B * G2[l] - l * m2) % 2147483629
                    count[k] = count.get(k, 0) + 1
                    l += 1
                k = (B * G1[q] - q * m1) % 2147483647 << 31 | (B * G2[q] - q * m2) % 2147483629
                ans += count.get(k, 0)
        return ans

    for _ in range(data[0]):
        N, K = data[p], data[p + 1]
        A = data[p + 2:p + 2 + N]
        first = [0] * (N + 2)  # 整数ごとの、乱数の置き場所
        for v in A:
            first[v + 1] += 1
        for v in range(1, N + 2):
            first[v] += first[v - 1]
        for B in data[p + 2 + N:p + 2 + N + K]:
            out.append(f"{each(N, A, first, B)} {kinds(N, A, B)}")
        p += 2 + N + K
    print("\n".join(out))


main()
```

計算量：O(K N)

## 間違えやすいところ

- 左はしが右はしより右になる組も、式の上では同じ値になることがあります。左はしを、右はしより前のものだけ加えます。

## 覚えておきたいこと

「回数がそろう」区間は、**ハッシュの同じ2か所**。種類の数が決まった区間は、集まりごとに、重ならない範囲に分かれる。
