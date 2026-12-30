# ABC439 F - Beautiful Kadomatsu

[問題ページ](https://atcoder.jp/contests/abc439/tasks/abc439_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最初が上りで、最後が下り**

## 問題の要約

順列 P の部分列のうち、「山（両隣より大きい所）の数が、谷（両隣より小さい所）の数より多い」ものの個数を、998244353 で割った余りで求めてください。

- N ≤ 3×10^5

## 考え方

山と谷は、必ず**交互に**現れます。だから、山の方が多いのは、「最初に現れるのも、最後に現れるのも山」のとき、つまり

- 最初の一歩が**上り**
- 最後の一歩が**下り**

のときだけです。途中はどうでもよいです。

`f[i]` = i 番目で終わる、長さ 2 以上で最初が上りの部分列の個数、とします。

```
f[i] = （i より左の f の合計） + （i より左の、P_i より小さい数の個数）
```

（前の部分列に加えるか、長さ 2 の上りを作るか）

答えは、「最後の一歩が j → i の下り」のものなので、i ごとに、左にあって P_j > P_i の f[j] を足したものです。

値を場所にした **BIT** を2つ（個数と f の合計）使います。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4
1 3 2 4
```

出力
```text
1
```

(1, 3, 2) だけです。

## コード

```python
def main():
    MOD = 998244353
    N = int(input())
    P = list(map(int, input().split()))
    count = [0] * (N + 1)
    total = [0] * (N + 1)
    everything = 0  # f の合計
    ans = 0
    for p in P:
        c = s = 0
        i = p
        while i:
            c += count[i]
            s += total[i]
            i &= i - 1
        ans += everything - s  # P_j が p より大きい f の合計
        f = (everything + c) % MOD
        everything = (everything + f) % MOD
        i = p
        while i <= N:
            count[i] += 1
            total[i] = (total[i] + f) % MOD
            i += i & -i
    print(ans % MOD)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 長さ 2 の部分列は、最初が上りなら最後も上りなので、答えに入りません。

## 覚えておきたいこと

山と谷は交互に来るので、個数の差は**最初と最後の向き**だけで決まる。
