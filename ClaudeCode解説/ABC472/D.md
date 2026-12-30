# ABC472 D - Bomber Mad

[問題ページ](https://atcoder.jp/contests/abc472/tasks/abc472_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：安全なマスを全部出発点にして、幅優先探索**

## 問題の要約

空マス `.` と爆弾 `#` のマス目があります。同じ行にも列にも爆弾がない空マスを、安全なマスとします。空マスだけを通り、K 回以下の移動で安全なマスに行ける空マスの個数を求めてください。

- H×W ≤ 5×10^5

## 考え方

マスごとに一番近い安全なマスを探すのではなく、**安全なマスの全部を、同時に出発点**にして、幅優先探索をします。移動は逆向きにもできるので、これで、どのマスについても、安全なマスまでの距離が分かります。

1. 爆弾のある行と列に、しるしを付ける
2. しるしのない行と列の交わるマスが、安全なマス（必ず空マス）
3. 距離が K 以下のマスを数える

## 小さい例で確認

入力
```text
3 3 1
...
...
#..
```

出力
```text
8
```

安全なマスは (1,2), (1,3), (2,2), (2,3) です。距離 1 で (1,1), (2,1), (3,2), (3,3) も入り、全部で 8 個です。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    H, W, K = int(data[0]), int(data[1]), int(data[2])
    S = data[3:]
    rows = [i for i in range(H) if "#" not in S[i]]
    bad = [False] * W
    for s in S:
        j = s.find("#")
        while j >= 0:
            bad[j] = True
            j = s.find("#", j + 1)
    columns = [j for j in range(W) if not bad[j]]
    w = W + 1
    # まわりを # で囲んで、1 列に並べる
    grid = "#" * (w + 1) + "#".join(S) + "#" * (w + 1)
    distance = [-1] * len(grid)
    queue = []
    for i in rows:
        for j in columns:
            v = (i + 1) * w + 1 + j
            distance[v] = 0
            queue.append(v)
    for v in queue:
        d = distance[v] + 1
        if d > K:
            break
        for u in (v - w, v - 1, v + 1, v + w):
            if distance[u] < 0 and grid[u] == ".":
                distance[u] = d
                queue.append(u)
    print(len(queue))


main()
```

計算量：O(H W)

## 間違えやすいところ

- 空マスごとに探索すると、間に合いません。

## 覚えておきたいこと

「一番近いどれかまでの距離」は、**全部を同時に出発点にした幅優先探索**。
