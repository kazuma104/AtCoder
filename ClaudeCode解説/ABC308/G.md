# ABC308 G - Minimum Xor Pair Query

[問題ページ](https://atcoder.jp/contests/abc308/tasks/abc308_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：XOR の最小は、並べたときの隣同士**

## 問題の要約

黒板に対して、「x を書く」「x を1つ消す」「2つの数の XOR の最小値を答える」を Q 回行ってください。

- Q ≤ 3×10^5

## 考え方

### 隣同士だけでよい

数を小さい順に並べると、XOR が最小になる組は、必ず**隣同士**の中にあります。

理由：a < b < c のとき、a と c で初めて違うビットを見ると、b はそのビットで a か c のどちらかと同じです。だから、`a XOR b` か `b XOR c` のどちらかは、`a XOR c` より小さくなります。

### セグメント木

出てくる数を全部先に調べて、小さい順に番号を付けます。セグメント木の区間ごとに、

- 今ある数の最小、最大
- 区間の中の「隣同士の XOR」の最小

を持ちます。左右の区間を合わせるときは、`（左の最大）XOR（右の最小）` も候補に加えます。

同じ数が2個以上あれば、その葉の最小は 0 です。答えは、いつも一番上の値です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
6
1 2
1 10
3
1 3
3
2 2
```

出力
```text
8
1
```

2 XOR 10 = 8、2 XOR 3 = 1 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    pos = 1
    queries = []
    for _ in range(data[0]):
        if data[pos] == 3:
            queries.append((3, 0))
            pos += 1
        else:
            queries.append((data[pos], data[pos + 1]))
            pos += 2
    values = sorted({x for t, x in queries if t != 3})
    place = {x: i for i, x in enumerate(values)}
    size = 1
    while size < len(values):
        size *= 2
    INF = 1 << 60
    low = [-1] * (2 * size)  # -1 は、数がないこと
    high = [-1] * (2 * size)
    best = [INF] * (2 * size)
    count = [0] * size
    out = []
    for t, x in queries:
        if t == 3:
            out.append(best[1])
            continue
        i = place[x]
        count[i] += 1 if t == 1 else -1
        v = i + size
        low[v] = high[v] = x if count[i] else -1
        best[v] = 0 if count[i] >= 2 else INF
        v >>= 1
        while v:
            a, b = 2 * v, 2 * v + 1
            if low[a] < 0:
                low[v], high[v], best[v] = low[b], high[b], best[b]
            elif low[b] < 0:
                low[v], high[v], best[v] = low[a], high[a], best[a]
            else:
                low[v], high[v] = low[a], high[b]
                best[v] = min(best[a], best[b], high[a] ^ low[b])
            v >>= 1
    print("\n".join(map(str, out)))


main()
```

計算量：O(Q log Q)

## 間違えやすいところ

- 同じ数が2つあるときの XOR は 0 です。

## 覚えておきたいこと

XOR の最小は、**小さい順に並べた隣同士**だけを調べればよい。
