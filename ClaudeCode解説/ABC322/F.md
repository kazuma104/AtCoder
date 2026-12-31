# ABC322 F - Vacation Query

[問題ページ](https://atcoder.jp/contests/abc322/tasks/abc322_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：0 と 1 の情報を両方持って、入れかえる**

## 問題の要約

0 と 1 の文字列に対して、「L〜R 文字目の 0 と 1 を反対にする」「L〜R 文字目の中で、1 が続く長さの最大を答える」を Q 回行ってください。

- N ≤ 5×10^5、Q ≤ 10^5

## 考え方

**遅延セグメント木**を使います。区間ごとに、次の情報を持ちます。

- 左端から続く 1 の長さ、右端から続く 1 の長さ、1 が続く長さの最大
- 同じものを、0 についても
- 区間の長さ

### 2つの区間を合わせる

1 が続く長さの最大は、「左の最大」「右の最大」「左の右端から続く分 + 右の左端から続く分」の一番大きいものです。左端から続く長さは、左の区間が全部 1 なら、右の区間にものびます。

### 反対にする

区間全体を反対にすると、**0 の情報と 1 の情報が入れかわる**だけです。だから、両方を持っておけば、中を見ないで更新できます。下の区間には、「後で反対にする」という印だけを付けておきます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
7 6
1101110
2 1 7
2 2 4
1 3 6
2 5 6
1 4 7
2 1 7
```

出力
```text
3
1
0
7
```

最後は全部が 1 になります。

## コード

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    N, Q = int(data[0]), int(data[1])
    S = data[2]
    size = 1
    log = 0
    while size < N:
        size *= 2
        log += 1
    length = [0] * (2 * size)
    # 数 c について、左から・右から・最大
    L = [[0] * (2 * size) for _ in range(2)]
    R = [[0] * (2 * size) for _ in range(2)]
    B = [[0] * (2 * size) for _ in range(2)]
    flip = bytearray(2 * size)
    for i in range(N):
        c = S[i] - 48
        length[size + i] = 1
        L[c][size + i] = R[c][size + i] = B[c][size + i] = 1

    def update(v):
        a, b = 2 * v, 2 * v + 1
        for c in (0, 1):
            Lc, Rc, Bc = L[c], R[c], B[c]
            Lc[v] = Lc[a] + (Lc[b] if Lc[a] == length[a] else 0)
            Rc[v] = Rc[b] + (Rc[a] if Rc[b] == length[b] else 0)
            Bc[v] = max(Bc[a], Bc[b], Rc[a] + Lc[b])

    def reverse(v):
        L[0][v], L[1][v] = L[1][v], L[0][v]
        R[0][v], R[1][v] = R[1][v], R[0][v]
        B[0][v], B[1][v] = B[1][v], B[0][v]
        flip[v] ^= 1

    def push(v):
        if flip[v]:
            reverse(2 * v)
            reverse(2 * v + 1)
            flip[v] = 0

    for v in range(size - 1, 0, -1):
        length[v] = length[2 * v] + length[2 * v + 1]
        update(v)
    out = []
    for q in range(3, 3 + 3 * Q, 3):
        l = int(data[q + 1]) - 1 + size
        r = int(data[q + 2]) + size
        for i in range(log, 0, -1):
            push(l >> i)
            push(r - 1 >> i)
        a, b = l, r
        left, right = [], []
        while a < b:
            if a & 1:
                left.append(a)
                a += 1
            if b & 1:
                b -= 1
                right.append(b)
            a >>= 1
            b >>= 1
        if data[q] == b"1":
            for v in left:
                reverse(v)
            for v in right:
                reverse(v)
            for i in range(1, log + 1):
                if l >> i << i != l:
                    update(l >> i)
                if r >> i << i != r:
                    update(r - 1 >> i)
        else:
            best = now = 0  # now = 今の右端から続く 1 の長さ
            L1, R1, B1 = L[1], R[1], B[1]
            for v in left + right[::-1]:
                best = max(best, B1[v], now + L1[v])
                now = now + length[v] if L1[v] == length[v] else R1[v]
            out.append(best)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + Q log N)

## 間違えやすいところ

- 区間を合わせる順番（左から右）を守ります。右側の区間は、集めた順の逆です。

## 覚えておきたいこと

「反対にする」更新は、**0 の情報と 1 の情報を両方**持てば、入れかえるだけで済む。
