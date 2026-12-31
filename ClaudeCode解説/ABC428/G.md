# ABC428 G - Necklace

[問題ページ](https://atcoder.jp/contests/abc428/tasks/abc428_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：バーンサイドの定理と、かけ算の世界の log**

## 問題の要約

宝石 i の美しさは b_i です。円形に並べて、美しさの積が x になるネックレス（回して同じものは1つと数える）の個数を、x = 2〜U のそれぞれについて、998244353 で割った余りで求めてください。

- N, U ≤ 5×10^5

## 考え方

### 回して同じものを1つと数える

長さ n の列を回して同じものをまとめるには、**バーンサイドの定理**を使います。長さ m の列（積が y）を d 回くり返した列（長さ `n = dm`、積が `y^d`）を考えると、ネックレスの個数は、

```
f(x) = Σ_{d, y: y^d = x} (φ(d) / d) × G(y)、   G(y) = Σ_m （長さ m、積が y の列の個数） / m
```

になります（φ はオイラーの関数）。

### G を求める

`c[a]` = 美しさが a の宝石の種類の数とします。長さごとに計算すると 18 回のたたみ込みが必要ですが、まとめてできます。

`Ω(n)` = n の素因数の個数（同じものも数える）とすると、`Ω(ab) = Ω(a) + Ω(b)` です。これを掛けることは、普通の関数の「微分」と同じはたらきをします。G は「−log(1 − c)」の形をしているので、微分した式から、

```
Ω(n) G(n) = Ω(n) c[n] + Σ_{a × b = n、a, b ≥ 2} c[a] × Ω(b) G(b)
```

が成り立ちます。右辺は n より小さい b だけなので、小さい n から順に、倍数へ配っていけば、`U log U` 回で全部求まります。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 8
2 2 4
```

出力
```text
2 0 4 0 0 0 6
```

積が 4 になるのは、宝石 3 だけ、または 2 の宝石2つの (1,1), (1,2), (2,2) で 4 通りです。

## コード

```python
import sys


def main():
    MOD = 998244353
    data = list(map(int, sys.stdin.buffer.read().split()))
    U = data[1]
    c = [0] * (U + 1)
    for b in data[2:]:
        c[b] += 1
    omega = [0] * (U + 1)  # 素因数の個数
    for p in range(2, U + 1):
        if omega[p] == 0:
            q = p
            while q <= U:
                for m in range(q, U + 1, q):
                    omega[m] += 1
                q *= p
    # H(n) = Ω(n) G(n)
    H = [omega[n] * c[n] for n in range(U + 1)]
    for b in range(2, U // 2 + 1):
        h = H[b] = H[b] % MOD
        if h:
            for a in range(2, U // b + 1):
                if c[a]:
                    H[a * b] = (H[a * b] + c[a] * h) % MOD
    inverse = [0] + [pow(i, -1, MOD) for i in range(1, 21)]
    G = [H[n] * inverse[omega[n]] % MOD for n in range(U + 1)]
    f = G[:]
    for d in range(2, 20):
        phi = 0
        for i in range(1, d + 1):
            x, y = i, d
            while y:
                x, y = y, x % y
            if x == 1:
                phi += 1
        w = phi * inverse[d] % MOD
        y = 2
        while y**d <= U:
            f[y**d] = (f[y**d] + w * G[y]) % MOD
            y += 1
    print(*f[2:])


main()
```

計算量：O(U log U)

## 間違えやすいところ

- 裏返して同じになるものは、別々に数えます（回転だけを考える）。

## 覚えておきたいこと

回して同じものの数え上げは**バーンサイドの定理**。積の条件のたたみ込みは、「倍数へ配る」ことで O(U log U)。
