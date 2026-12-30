# ABC383 C - Humidifier 3

[問題ページ](https://atcoder.jp/contests/abc383/tasks/abc383_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部の加湿器から、同時に幅優先探索**

## 問題の要約

H×W のマスに、壁 `#`、床 `.`、加湿器 `H` があります。どれかの加湿器から、壁を通らず D 回以下の移動で行ける床のマス（加湿器のマスも含む）は何個ありますか。

- H, W ≤ 1000

## 考え方

加湿器ごとに調べると時間がかかります。そこで、**全部の加湿器を、最初に距離 0 としてキューに入れて**、幅優先探索を1回だけ行います。すると、マスごとに「一番近い加湿器までの距離」が分かります。

距離が D になったら、そこから先へは進みません。訪れたマスの個数が答えです。

まわりを壁で囲み、マスを1つの番号で表すと、簡単で速くなります。

## 小さい例で確認

入力
```text
3 4 1
H...
#..H
.#.#
```

出力
```text
5
```

H の2マスと、その隣の床の3マスです。

## コード

```python
import sys


def main():
    H, W, D = map(int, input().split())
    w = W + 2
    S = "#" * w + "".join("#" + input() + "#" for _ in range(H)) + "#" * w
    free = [c != "#" for c in S]
    now = [i for i, c in enumerate(S) if c == "H"]
    for i in now:
        free[i] = False
    ans = len(now)
    for _ in range(D):
        after = []
        for v in now:
            for u in (v - 1, v + 1, v - w, v + w):
                if free[u]:
                    free[u] = False
                    after.append(u)
        if not after:
            break
        ans += len(after)
        now = after
    print(ans)


main()
```

計算量：O(HW)

## 間違えやすいところ

- 加湿器のマスも、数に入れます。

## 覚えておきたいこと

「どれかの出発点から近い所」は、**出発点を全部キューに入れて**1回で探索する。
