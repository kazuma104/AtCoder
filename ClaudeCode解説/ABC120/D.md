# ABC120 D - Decayed Bridges

[問題ページ](https://atcoder.jp/contests/abc120/tasks/abc120_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：逆から Union-Find**

## 問題の要約

N 個の島と M 本の橋があり、1番目の橋から順に壊れます。橋が1本壊れるたびに、行き来できない島の組の数を求めてください。

- N, M ≤ 10^5

## 考え方

### 時間を逆に見る

つながりを「切る」のは難しいですが、「つなぐ」のは Union-Find で簡単です。そこで、**最後の橋から逆に**、橋を1本ずつ作っていくと考えます。

### 組の数の変化

橋が1本もないとき、行き来できない組は `N(N−1)÷2` です。

橋でつないだとき、違うグループ（大きさ a と b）がつながると、行き来できる組が **a × b** 増えます。その分だけ、行き来できない組が減ります。

i 番目の橋が壊れた直後の答えは、「i+1 番目以降の橋だけがある状態」の値です。

## 小さい例で確認

入力
```text
3 2
1 2
2 3
```

出力
```text
2
3
```

橋1が壊れると、2–3 だけがつながっているので、行き来できない組は2つ。橋2も壊れると3つです。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
bridges = [tuple(map(int, input().split())) for _ in range(M)]

parent = list(range(N + 1))
size = [1] * (N + 1)


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


ans = []
bad = N * (N - 1) // 2  # 行き来できない組の数
for a, b in reversed(bridges):
    ans.append(bad)  # この橋を作る前 = この橋が壊れた直後
    a, b = find(a), find(b)
    if a != b:
        bad -= size[a] * size[b]
        if size[a] < size[b]:
            a, b = b, a
        parent[b] = a
        size[a] += size[b]
print("\n".join(map(str, reversed(ans))))
```

計算量：O((N + M) log N)

## 間違えやすいところ

- 答えは逆の順番で求まるので、最後に逆に直して出力します。

## 覚えておきたいこと

「壊れていく」問題は、**逆から見て、つないでいく**。
