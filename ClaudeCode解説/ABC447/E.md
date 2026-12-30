# ABC447 E - Divide Graph

[問題ページ](https://atcoder.jp/contests/abc447/tasks/abc447_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：高い辺から順に残し、2つになったら切る**

## 問題の要約

連結なグラフから辺を消して、連結成分をちょうど2つにします。辺 i を消すコストは 2^i です。コストの合計の最小を、998244353 で割った余りで求めてください。

- N, M ≤ 2×10^5

## 考え方

2^i は、`1 + 2 + … + 2^{i−1}` より大きいです。だから、番号の大きい辺を残すことが、それより小さい辺を全部残すことよりも大切です。

番号の**大きい辺から順に**見て、残せるなら残します。残せないのは、「残すと、全体が1つにつながってしまう」ときだけです。

**Union-Find** で、連結成分の個数を数えながら進めます。

- 両はしがもう同じ成分：残す
- 違う成分で、成分が3つ以上ある：残して、つなぐ
- 違う成分で、成分がちょうど2つ：つなげないので、消す（コストに 2^i を足す）

## 小さい例で確認

入力
```text
4 4
1 2
2 3
1 3
3 4
```

出力
```text
6
```

辺 4 (3-4)、辺 3 (1-3) を残すと 2 つになり、辺 2 と辺 1 を消して 2² + 2¹ です。

## コード

```python
import sys


def main():
    MOD = 998244353
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    parent = list(range(N + 1))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    count = N
    ans = 0
    for i in range(M, 0, -1):
        u, v = find(data[2 * i]), find(data[2 * i + 1])
        if u == v:
            continue
        if count > 2:
            parent[u] = v
            count -= 1
        else:
            ans += pow(2, i, MOD)
    print(ans % MOD)


main()
```

計算量：O(M log N)

## 間違えやすいところ

- 余りをとった後の数で大小をくらべてはいけません。

## 覚えておきたいこと

コストが 2^i のときは、**大きい方から順に貪欲**。
