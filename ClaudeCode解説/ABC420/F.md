# ABC420 F - kirinuki

[問題ページ](https://atcoder.jp/contests/abc420/tasks/abc420_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：高さの山をスタックでたどり、個数は表から引く**

## 問題の要約

N×M のマス目で、全部 `.` で、マスの数が K 以下の長方形の個数を求めてください。

- N×M ≤ 5×10^6

## 考え方

### 下の行を決める

長方形の一番下の行を決めます。列ごとに、「そこから上へ `.` が何個続くか」を高さとすると、ヒストグラムの中の長方形を数える問題になります。

### 高さごとに分ける

高さ t の長方形は、「高さ t 以上が続く範囲」の中に、横に置けます。範囲の幅を W とすると、幅 w の置き方は `W − w + 1` 通りです。面積の条件から、w は `K ÷ t` 以下です。だから、

```
g(W, t) = Σ_{w = 1}^{min(W, K ÷ t)} (W − w + 1)
```

通りです。

### まとめて足す

範囲の幅が W のままで、高さが p + 1 〜 h と変わるとき、`Σ_{t = p+1}^{h} g(W, t)` が必要です。これは、`G[W][h] = Σ_{t ≤ h} g(W, t)` という表を作っておけば、引き算1回で済みます。W ≤ M、h ≤ N なので、表の大きさは N×M だけです。

ヒストグラムの範囲は、**スタック**で、左から順に求められます。低い棒が来るたびに、スタックの高い棒を取り出し、「取り出した棒の高さから、次に高い棒の高さまで」の分を足します。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2 3 3
...
.#.
```

出力
```text
10
```

1マスが 5 個、2マスが横 2 個と縦 2 個、3マスが横 1 個です。

## コード

```python
import sys


def main():
    N, M, K = map(int, sys.stdin.readline().split())
    # G[W * (N + 1) + h]
    G = [0] * ((M + 1) * (N + 1))
    for W in range(1, M + 1):
        base = W * (N + 1)
        s = 0
        for t in range(1, N + 1):
            w = K // t
            if w > W:
                w = W
            s += w * (2 * W - w + 1) // 2
            G[base + t] = s
    height = [0] * (M + 1)  # 最後に、高さ 0 の番兵
    left = [0] * (M + 2)  # スタック：範囲の左はし
    tall = [0] * (M + 2)  # スタック：高さ
    ans = 0
    for _ in range(N):
        row = sys.stdin.readline()
        for j in range(M):
            if row[j] == ".":
                height[j] += 1
            else:
                height[j] = 0
        top = 0  # スタックの一番上（0 番は、高さ 0 の番兵）
        for j in range(M + 1):
            h = height[j]
            l = j
            while tall[top] > h:
                l = left[top]
                low = tall[top - 1]
                if low < h:
                    low = h
                base = (j - l) * (N + 1)
                ans += G[base + tall[top]] - G[base + low]
                top -= 1
            if tall[top] < h:
                top += 1
                tall[top] = h
                left[top] = l
    print(ans)


main()
```

計算量：O(NM)

## 間違えやすいところ

- 高さごとに1つずつ足すと、`N × N × M` 回になることがあります。

## 覚えておきたいこと

長方形の数え上げは、**下の行を決めてヒストグラム**にする。面積の条件は、先に表にしておく。
