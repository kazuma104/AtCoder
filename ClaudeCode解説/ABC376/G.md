# ABC376 G - Treasure Hunting

[問題ページ](https://atcoder.jp/contests/abc376/tasks/abc376_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：価値の割合が大きいかたまりを、親にくっつける**

## 問題の要約

根のある木で、頂点 i に宝がある確率は a_i に比例します。親が探索済みの頂点を、1回に1つずつ探索します。宝を見つけるまでの回数の期待値を最小にしてください（mod 998244353。テストケースは T 個、N の合計は 2×10^5 以下）。

## 考え方

探索する順番を決めると、`Σ a_i × （i が何番目か）` を最小にする問題になります（最後に a の合計で割る）。条件は、「親が子より先」です。

### くっつける

条件がなければ、a の大きい順が最善です。

一番大きい a の頂点 v は、親を探索したら**すぐ次に**探索するのが最善です。だから、v を親の後ろにくっつけて、1つの**かたまり**にしてよいです。

かたまり同士も、「a の平均（`合計 ÷ 個数`）」が大きい方を先にするのが最善と分かるので、同じように、平均が一番大きいかたまりを、親のかたまりの後ろにくっつけることをくり返します。

### 値の計算

かたまり c を、親のかたまり p の後ろにくっつけると、c の中の全部の順番が、p の個数の分だけ後ろにずれます。だから、`（p の個数） × （c の a の合計）` を足します。

根のかたまりには、根（個数 0、a = 0 とする）を入れておきます。全部が根のかたまりにくっついたら終わりです。

平均は小数で持ちます。違う平均の差は、小数の誤差より十分大きいので、順番を間違えることはありません。親のかたまりは **UnionFind** で探します。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
1
3
0 0 1
1 2 6
```

出力
```text
443664159
```

1 → 3 → 2 の順で、1×1 + 6×2 + 2×3 = 19 が最小です。19/9 の余りを答えます。

## コード

```python
import sys
from heapq import heapify, heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    MOD = 998244353
    p = 1
    out = []
    for _ in range(data[0]):
        N = data[p]
        up = [0] + data[p + 1:p + 1 + N]
        total = [0] + data[p + 1 + N:p + 1 + 2 * N]
        p += 1 + 2 * N
        count = [0] + [1] * N
        group = list(range(N + 1))
        S = sum(total)
        ans = S  # どの頂点も、自分のかたまりの 1 番目
        heap = [(-float(total[v]), v << 18 | 1) for v in range(1, N + 1)]  # (−平均, 番号と個数)
        heapify(heap)
        while heap:
            _, x = heappop(heap)
            c, size = x >> 18, x & 262143
            if group[c] != c or count[c] != size:
                continue  # 古い情報
            q = up[c]  # 親のかたまりの代表
            while group[q] != q:
                group[q] = group[group[q]]
                q = group[q]
            ans += count[q] * total[c]
            group[c] = q
            count[q] += count[c]
            total[q] += total[c]
            if q:
                heappush(heap, (-total[q] / count[q], q << 18 | count[q]))
        out.append(ans % MOD * pow(S, -1, MOD) % MOD)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 今行ける頂点の中で a が大きいものを選ぶだけだと、a の小さい頂点の後ろにある大きい頂点を見落とします。

## 覚えておきたいこと

「親が先」の順番決めは、**平均が一番大きいかたまりを、親の後ろにくっつける**。
