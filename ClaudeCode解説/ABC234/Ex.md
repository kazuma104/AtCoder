# ABC234 Ex - Enumerate Pairs

[問題ページ](https://atcoder.jp/contests/abc234/tasks/abc234_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1辺Kの箱に分ける**

## 問題の要約

平面の N 個の点から、距離が K 以下の組を全部答えてください（組は 4×10^5 個以下と保証されている）。

- N ≤ 2×10^5

## 考え方

全部の組を調べると、約200億回になります。

### 箱に分ける

平面を、1辺が K の**正方形の箱**に分けます。距離が K 以下の2点は、必ず「同じ箱」か「隣（斜めも含む）の箱」に入っています。だから、自分の箱と周りの箱の点だけを調べれば十分です。

### 調べる数は多くならない

1つの箱にたくさんの点があると、その中には距離が K 以下の組もたくさんできます（箱を4つに分けると、同じ部分に入った2点は必ず K 以下）。答えが 4×10^5 個以下と決まっているので、調べる組の数も、その数倍くらいにしかなりません。

同じ組を2回調べないように、「自分の箱」と「隣の8個のうち4個」だけを見ます。

## 小さい例で確認

入力
```text
3 5
0 0
3 4
9 9
```

出力
```text
1
1 2
```

1と2の距離はちょうど5です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, K = data[0], data[1]
    X = data[2::2]
    Y = data[3::2]
    WIDTH = 1 << 31
    boxes = {}
    for i in range(N):
        boxes.setdefault((X[i] // K + 1) * WIDTH + Y[i] // K + 1, []).append(i)

    limit = K * K
    pairs = []
    for key, box in boxes.items():
        # 右、左下、下、右下の箱（反対側からは調べない）
        others = []
        for step in (1, WIDTH - 1, WIDTH, WIDTH + 1):
            if key + step in boxes:
                others += boxes[key + step]
        for k, p in enumerate(box):
            x, y = X[p], Y[p]
            for group in (box[k + 1:], others):
                for q in group:
                    if (x - X[q])**2 + (y - Y[q])**2 <= limit:
                        pairs.append((p, q) if p < q else (q, p))
    pairs.sort()
    print(len(pairs))
    print("\n".join(f"{p + 1} {q + 1}" for p, q in pairs))


main()
```

計算量：O((N + 答えの数) × 定数 + 並べ替え)

## 間違えやすいところ

- ルートを計算すると誤差が出るので、2乗のままくらべます。

## 覚えておきたいこと

「距離が K 以下」の組は、**1辺 K の箱**に分けて、周りの箱だけ調べる。
