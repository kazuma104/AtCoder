# ABC255 Ex - Range Harvest Query

[問題ページ](https://atcoder.jp/contests/abc255/tasks/abc255_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最後に収穫した日を区間で持つ**

## 問題の要約

N 本の木があり、i 番目の木には毎朝 i 個の実が増えます。D_i 日目の夜に L_i〜R_i 番目の木の実を全部収穫します。毎回の収穫数を答えてください（998244353 で割った余り）。

- N, D ≤ 10^18、Q ≤ 2×10^5

## 考え方

木 i を最後に収穫した日を `last_i` とすると、今回とれる実は `i × (D − last_i)` 個です。合計は、

```
D × (i の合計) − (i × last_i の合計)
```

### 座標圧縮

木は多すぎますが、質問の L と R+1 で区切ると、同じ区切りの中の木は、いつも同じ last を持ちます。区切りは最大40万個です。区切り k の「i の合計」を `w_k` とします。

### 遅延セグメント木

区切りごとに `w_k × last_k` を持ち、

- 範囲の合計を求める
- 範囲の last を全部 D にする（合計は `D × (w の合計)` になる）

という2つの操作をします。これは**遅延セグメント木**でできます。

計算が多いので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5 2
1 1 3
3 2 5
```

出力
```text
6
37
```

2回目は、2, 3 番は2日分、4, 5 番は3日分で 4 + 6 + 12 + 15 = 37 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    MOD = 998244353
    D = data[2::3]
    L = data[3::3]
    R = [r + 1 for r in data[4::3]]
    points = sorted(set(L + R))
    index = {p: i for i, p in enumerate(points)}
    n = max(1, len(points) - 1)
    LOG = (n - 1).bit_length()
    SIZE = 1 << LOG
    weight = [0] * (2 * SIZE)  # 木の番号の合計
    value = [0] * (2 * SIZE)  # 番号 × 最後の日 の合計
    lazy = [-1] * (2 * SIZE)
    for k in range(len(points) - 1):
        a, b = points[k], points[k + 1]
        weight[SIZE + k] = (a + b - 1) * (b - a) // 2 % MOD
    for i in range(SIZE - 1, 0, -1):
        weight[i] = (weight[2 * i] + weight[2 * i + 1]) % MOD

    def push(i):  # 予定を子に伝える
        x = lazy[i]
        if x >= 0:
            a = 2 * i
            value[a] = weight[a] * x % MOD
            lazy[a] = x
            a += 1
            value[a] = weight[a] * x % MOD
            lazy[a] = x
            lazy[i] = -1

    out = []
    for q in range(Q):
        d = D[q] % MOD
        first = SIZE + index[L[q]]
        last = SIZE + index[R[q]] - 1
        for h in range(LOG, 0, -1):
            push(first >> h)
            if first >> h != last >> h:
                push(last >> h)
        l, r = first, last + 1
        total = 0  # D × 番号 − 番号 × 最後の日
        while l < r:
            if l & 1:
                x = weight[l] * d % MOD
                total += x - value[l]
                value[l] = x
                lazy[l] = d
                l += 1
            if r & 1:
                r -= 1
                x = weight[r] * d % MOD
                total += x - value[r]
                value[r] = x
                lazy[r] = d
            l >>= 1
            r >>= 1
        for h in range(1, LOG + 1):
            for i in (first >> h, last >> h):
                if lazy[i] < 0:
                    value[i] = (value[2 * i] + value[2 * i + 1]) % MOD
        out.append(total % MOD)
    print("\n".join(map(str, out)))


main()
```

計算量：O(Q log Q)

## 間違えやすいところ

- 同じ木を、最後に収穫した日の後の分だけ数えます。

## 覚えておきたいこと

範囲が大きすぎるときは**座標圧縮**。「範囲を同じ値にする + 合計」は遅延セグメント木。
