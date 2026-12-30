# ABC364 F - Range Connect MST

[問題ページ](https://atcoder.jp/contests/abc364/tasks/abc364_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：隣同士がもうつながっている所を飛ばす**

## 問題の要約

頂点 1〜N に、頂点 N + i（i = 1〜Q）を加え、L_i〜R_i の全部の頂点と重み C_i の辺でつなぎます。最小全域木の重みを求めてください（つながらなければ −1）。

- N, Q ≤ 2×10^5

## 考え方

重み C の小さい順に見る、**クラスカル法**です。

質問 i の辺を全部加えると、新しい頂点と、L_i〜R_i の頂点が、1つにつながります。使う辺の本数は、

- 新しい頂点をつなぐ1本
- L_i〜R_i の中が、今いくつかのかたまりに分かれていれば、（かたまりの個数 − 1）本

です。

かたまりは、いつも「連続する範囲」になっています。だから、「j と j + 1 がまだつながっていない」所だけを数えればよく、一度つながった所は、次からは飛ばします。

飛ばすためには、`next[j]` = 「j 以上で、まだ右とつながっていない最初の場所」を、UnionFind と同じように、道を縮めながら持ちます。1つの場所は1回しかつながらないので、全体で O(N) 回です。

最後に、N − 1 か所が全部つながっていれば、答えが出せます。

## 小さい例で確認

入力
```text
4 3
1 2 2
1 3 4
2 4 5
```

出力
```text
22
```

2 × 2 + 4 × 2 + 5 × 2 = 22 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    queries = sorted(zip(data[4::3], data[2::3], data[3::3]))
    next_ = list(range(N + 1))  # j 以上で、右とつながっていない最初の場所
    total = 0
    joined = 0
    for c, l, r in queries:
        total += c
        j = l
        while True:
            while next_[j] != j:
                next_[j] = next_[next_[j]]
                j = next_[j]
            if j >= r:
                break
            next_[j] = j + 1  # j と j+1 をつなぐ
            total += c
            joined += 1
    print(total if joined == N - 1 else -1)


main()
```

計算量：O((N + Q) log (N + Q))

## 間違えやすいところ

- 新しい頂点の分の1本も、必ず数えます。

## 覚えておきたいこと

「範囲を全部つなぐ」は、**もうつながった所を飛ばす** UnionFind で、合計 O(N)。
