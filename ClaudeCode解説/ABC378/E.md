# ABC378 E - Mod Sigma Problem

[問題ページ](https://atcoder.jp/contests/abc378/tasks/abc378_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：余りがマイナスになる組の数だけ M を足す**

## 問題の要約

数列 A の全部の区間について、「合計を M で割った余り」を合計してください。

- N, M ≤ 2×10^5

## 考え方

先頭からの合計を M で割った余りを `P_0 = 0, P_1, …, P_N` とします。区間 (l, r] の合計の余りは、

- `P_r ≥ P_l` なら `P_r − P_l`
- `P_r < P_l` なら `P_r − P_l + M`

です。だから、r ごとに、

```
P_r × r − （P_0 〜 P_{r−1} の合計） + M × （P_l > P_r となる l < r の個数）
```

を足していけばよいです。

最後の個数は、余りの値を場所とする **BIT** で数えます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 4
2 5 0
```

出力
```text
10
```

2, 3, 3, 1, 1, 0 で、合計 10 です。

## コード

```python
def main():
    N, M = map(int, input().split())
    A = list(map(int, input().split()))
    bit = [0] * (M + 1)

    def add(p):  # 余り p を加える
        i = p + 1
        while i <= M:
            bit[i] += 1
            i += i & -i

    add(0)
    p = 0
    total = 0  # 今までの P の合計
    ans = 0
    for r, a in enumerate(A, 1):
        p = (p + a) % M
        small = 0  # p 以下の個数
        i = p + 1
        while i:
            small += bit[i]
            i &= i - 1
        ans += p * r - total + M * (r - small)
        add(p)
        total += p
    print(ans)


main()
```

計算量：O(N log M)

## 間違えやすいところ

- 合計の全体を M で割るのではなく、区間ごとに余りを取ってから足します。

## 覚えておきたいこと

余りの差は、**逆転する組の数だけ M を足す**（転倒数と同じ数え方）。
