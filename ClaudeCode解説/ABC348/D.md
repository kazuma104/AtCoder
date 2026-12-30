# ABC348 D - Medicines on Grid

[問題ページ](https://atcoder.jp/contests/abc348/tasks/abc348_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：薬から薬へ、届くかどうかのグラフ**

## 問題の要約

H×W のマスで、S から T まで行きます。1マス進むとエネルギーが1減り、0 では動けません。N 個の薬があり、その場所で使うと、エネルギーを E_i に**変えられます**。最初のエネルギーは 0 です。T に行けるか判定してください。

- H, W ≤ 200、N ≤ 300

## 考え方

「マスとエネルギー」を状態にすると、多すぎます。

薬を使うと、エネルギーは必ず E_i になります。だから、「**薬 i を使ったところ**」を1つの状態とすれば、前のことは忘れてよいです。

薬 i の場所から**幅優先探索**を行うと、距離が E_i 以下のマスに行けます。その中にある薬は、次に使えます。T があれば、答えは Yes です。

S の場所に薬がなければ、最初から動けないので No です。S の薬から始めて、使える薬を順に広げていきます。1つの薬について幅優先探索は1回だけなので、全体で `300 × 40000` = 1200万マスです。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4 4
S...
#..#
#...
..#T
4
1 1 3
1 3 5
3 2 1
2 3 1
```

出力
```text
Yes
```

(1,1) の薬で (1,3) まで行き、そこの薬で T に着けます。

## コード

```python
def main():
    H, W = map(int, input().split())
    w = W + 2  # まわりを壁で囲んで 1 列にする
    A = "#" * w + "".join("#" + input() + "#" for _ in range(H)) + "#" * w
    energy = [0] * len(A)  # その場所の薬
    for _ in range(int(input())):
        r, c, e = map(int, input().split())
        energy[r * w + c] = e
    start, goal = A.index("S"), A.index("T")
    used = {start}  # 使うことにした薬の場所
    stack = [start]
    while stack:
        s = stack.pop()
        dist = [-1] * len(A)
        dist[s] = 0
        queue = [s]
        for v in queue:
            if v == goal:
                print("Yes")
                return
            if energy[v] and v not in used:
                used.add(v)
                stack.append(v)
            if dist[v] == energy[s]:  # これ以上進めない
                continue
            for u in (v + 1, v - 1, v + w, v - w):
                if A[u] != "#" and dist[u] < 0:
                    dist[u] = dist[v] + 1
                    queue.append(u)
    print("No")


main()
```

計算量：O(N × H × W)

## 間違えやすいところ

- 薬は使わないこともできます。通っただけで、エネルギーが変わるわけではありません。

## 覚えておきたいこと

「使うと決まった値になる」ものは、**使ったところを状態**にして、そこから届く範囲を調べる。
