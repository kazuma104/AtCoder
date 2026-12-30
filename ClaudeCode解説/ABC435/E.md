# ABC435 E - Cover query

[問題ページ](https://atcoder.jp/contests/abc435/tasks/abc435_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：塗った区間はとばす Union-Find**

## 問題の要約

N 個の白いマスに、「L〜R を黒く塗る」ことを Q 回行います。そのたびに、白いマスの個数を答えてください。

- N ≤ 10^9、Q ≤ 2×10^5

## 考え方

N は大きいですが、区間のはしになる座標は 2Q 個だけです。先に全部読み、はしの座標（L と R + 1）で、マスを**小さい区間**に分けます。どの小さい区間も、全部が同時に塗られます。

小さい区間は、一度塗ったら、もう数える必要がありません。そこで、「場所 i 以後の、まだ塗っていない最初の区間」を **Union-Find** で持ちます。塗った区間は、次の区間とつなげます。

どの区間も1回しか塗られないので、全体で O(Q log Q) くらいです。

## 小さい例で確認

入力
```text
10 3
2 4
6 8
3 7
```

出力
```text
7
4
3
```

3 回目は 5 だけが新しく塗られます。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    L = data[2::2]
    R = [r + 1 for r in data[3::2]]
    points = sorted(set(L + R))
    index = {x: i for i, x in enumerate(points)}
    parent = list(range(len(points)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    white = N
    out = []
    for l, r in zip(L, R):
        end = index[r]
        i = find(index[l])
        while i < end:
            white -= points[i + 1] - points[i]
            parent[i] = i + 1
            i = find(i)
        out.append(white)
    print("\n".join(map(str, out)))


main()
```

計算量：O(Q log Q)

## 間違えやすいところ

- マスを1つずつ持つと、10 億個になります。

## 覚えておきたいこと

「塗ったら終わり」の区間は、**座標圧縮 + 次の白い区間へとぶ Union-Find**。
