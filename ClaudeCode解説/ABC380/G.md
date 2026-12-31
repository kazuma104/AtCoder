# ABC380 G - Another Shuffle Window

[問題ページ](https://atcoder.jp/contests/abc380/tasks/abc380_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：窓の中の転倒数だけが、平均の値に変わる**

## 問題の要約

順列 P の、長さ K の連続する部分を1つ同じ確率で選び、その中を無作為に並べ替えます。転倒数（大きい数が左にある組の個数）の期待値を求めてください（mod 998244353）。

- N ≤ 2×10^5

## 考え方

窓の中を並べ替えても、「窓の外同士の組」と「窓の外と中の組」の大小の関係の個数は変わりません（中のものの順番だけが変わるため）。

変わるのは、**窓の中同士の組**だけです。並べ替えた後は、どの組も 1/2 の確率で逆になるので、期待値は `K (K − 1) / 4` です。

だから、答えは、

```
（全体の転倒数） − （窓の中の転倒数の平均） + K (K − 1) / 4
```

です。

窓の中の転倒数は、窓を1つずつずらしながら、**BIT** で求めます。

- 右に x を加える：窓の中の、x より大きいものの個数を足す
- 左の y を除く：窓の中の、y より小さいものの個数を引く

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4 2
1 4 2 3
```

出力
```text
166374061
```

2 − (0 + 1 + 0) ÷ 3 + 1/2 = 13/6 です。

## コード

```python
def main():
    N, K = map(int, input().split())
    P = list(map(int, input().split()))
    MOD = 998244353

    def sliding(width):  # 長さ width の窓の転倒数の、全部の窓についての合計
        bit = [0] * (N + 1)
        inversions = 0
        total = 0
        for r in range(N):
            x = P[r]
            size = min(r, width)  # 今、窓に入っている個数
            if r >= width:  # 左を除く
                y = P[r - width]
                i = y
                while i <= N:
                    bit[i] -= 1
                    i += i & -i
                s = 0
                i = y
                while i:
                    s += bit[i]
                    i &= i - 1
                inversions -= s
                size -= 1
            s = 0
            i = x
            while i:
                s += bit[i]
                i &= i - 1
            inversions += size - s
            i = x
            while i <= N:
                bit[i] += 1
                i += i & -i
            if r >= width - 1:
                total += inversions
        return total

    average = sliding(K) % MOD * pow(N - K + 1, -1, MOD)
    print((sliding(N) - average + K * (K - 1) * pow(4, -1, MOD)) % MOD)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 転倒数は大きくなるので、途中で余りを取らずに、最後に取ります。

## 覚えておきたいこと

並べ替えで変わるのは、**中同士の組だけ**。その期待値は「組の数 ÷ 2」。
