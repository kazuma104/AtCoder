# ABC415 E - Hungry Takahashi

[問題ページ](https://atcoder.jp/contests/abc415/tasks/abc415_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ゴールから逆に、必要な枚数を求める**

## 問題の要約

H×W のマスを、左上から右下へ、右か下に進みます。マス (i, j) では A 枚のコインを拾い、k 日目に P_k 枚を使います（足りないと倒れる）。倒れずにゴールできるための、最初のコインの最小の枚数を求めてください。

- H×W ≤ 2×10^5

## 考え方

前から順に考えると、「残りの枚数」と「最初に必要だった枚数」の両方を考えることになり、難しいです。

**ゴールから逆に**考えます。`need[i][j]` = マス (i, j) に着いたとき（まだコインを拾う前）に、必要な最小の枚数、とします。

このマスで A 枚拾い、P 枚使った後に、次のマスの need 以上が残っていなければなりません。

```
need[i][j] = max( 0, min(need[下], need[右]) + P − A[i][j] )
```

ゴールのマスでは、次の need を 0 とします。日にちは、マスの場所から `i + j` 番目と決まります。

## 小さい例で確認

入力
```text
2 2
3 2
4 1
1 3 6
```

出力
```text
2
```

(1,1) → (2,1) → (2,2) と進むと、合計 8 枚拾い、10 枚使います。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W = data[0], data[1]
    A = data[2:2 + H * W]
    P = data[2 + H * W:]
    INF = 1 << 60
    need = [INF] * (W + 1)  # 1 つ下の行の値
    for i in range(H - 1, -1, -1):
        for j in range(W - 1, -1, -1):
            after = min(need[j], need[j + 1])
            if i == H - 1 and j == W - 1:
                after = 0
            need[j] = max(0, after + P[i + j] - A[i * W + j])
        need[W] = INF
    print(need[0])


main()
```

計算量：O(HW)

## 間違えやすいところ

- 必要な枚数がマイナスになったら 0 にします。余った分を、前に使うことはできません。

## 覚えておきたいこと

「途中で足りなくならない」最小は、**ゴールから逆に**必要な量を求める。
