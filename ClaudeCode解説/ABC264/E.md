# ABC264 E - Blackout 2

[問題ページ](https://atcoder.jp/contests/abc264/tasks/abc264_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：逆から見ると、つなぐだけ**

## 問題の要約

N 個の都市と M 個の発電所が電線でつながっています。電線が順に Q 本切れるとき、毎回の後で、発電所につながっている都市の数を答えてください。

- N + M ≤ 2×10^5、E ≤ 5×10^5

## 考え方

**Union-Find** は、つなぐことは得意ですが、切ることはできません。そこで、**時間を逆に**します。

- 最後まで切れない電線を、先に全部つなぐ
- 最後の事件から順に、切れた電線を**つなぎ直す**

発電所は、全部まとめて1つの頂点（頂点 0）と考えます。すると、答えは「頂点 0 と同じグループの都市の数」= `グループの大きさ − 1` です。

電線をつなぎ直す**前**の値が、その事件の直後の答えです。

## 小さい例で確認

入力
```text
3 1 3
1 4
1 2
2 3
2
2
1
```

出力
```text
1
0
```

1-2 が切れると都市1だけ、次に 1-4 が切れると 0 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, E = data[:3]
    U = [u if u <= N else 0 for u in data[3:3 + 2 * E:2]]  # 発電所は全部 0
    V = [v if v <= N else 0 for v in data[4:3 + 2 * E:2]]
    X = [x - 1 for x in data[4 + 2 * E:]]
    parent = list(range(N + 1))
    size = [1] * (N + 1)

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def unite(i):
        a, b = find(U[i]), find(V[i])
        if a != b:
            if size[a] < size[b]:
                a, b = b, a
            parent[b] = a
            size[a] += size[b]

    cut = [False] * E
    for x in X:
        cut[x] = True
    for i in range(E):
        if not cut[i]:
            unite(i)
    ans = []
    for x in reversed(X):
        ans.append(size[find(0)] - 1)
        unite(x)
    print("\n".join(map(str, reversed(ans))))


main()
```

計算量：O(N + E)（ほぼ）

## 間違えやすいところ

- 答えを記録してから、電線をつなぎます。順番を逆にしないようにします。

## 覚えておきたいこと

「切っていく」問題は、**逆から見て「つないでいく」**にすれば Union-Find が使える。
