# ABC424 D - 2x2 Erasing 2

[問題ページ](https://atcoder.jp/contests/abc424/tasks/abc424_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1行上の形だけを覚える**

## 問題の要約

白と黒のマス目があります。黒いマスを白に塗り替えて、2×2 の全部が黒の部分をなくします。塗り替えるマスの最小の個数を求めてください（テストケースは T 個）。

- H, W ≤ 7、T ≤ 100

## 考え方

上の行から順に、「この行の、黒のまま残すマス」を決めます。2×2 の条件は、隣り合う2行だけの関係なので、覚えるのは**1行上の形**だけで十分です（ビット DP）。

`dp[形]` = 今の行の残すマスがその形のときの、塗り替えた個数の最小

- 残すマスは、もとから黒のマスの中から選ぶ
- 上の行の形 p と、今の形 q が「2×2 の黒を作る」のは、`r = p & q`（両方黒の列）で、`r & (r >> 1)` が 0 でないとき

形は 128 通り以下なので、1行につき `128 × 128` 通りです。だめな組かどうかを、先に表にしておきます。

## 小さい例で確認

入力
```text
2
2 2
##
##
3 4
####
####
####
```

出力
```text
1
2
```

2つ目は、真ん中の行の 2 マスを塗り替えます。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    ok = [r & (r >> 1) == 0 for r in range(128)]
    ones = [bin(r).count("1") for r in range(128)]
    p = 1
    for _ in range(int(data[0])):
        H, W = int(data[p]), int(data[p + 1])
        dp = {0: 0}  # 上に何もない行がある、と考える
        for i in range(H):
            row = int(data[p + 2 + i].replace("#", "1").replace(".", "0"), 2)
            total = ones[row]
            new = {}
            for q in range(1 << W):
                if q & ~row == 0:
                    new[q] = total - ones[q] + min(
                        [c for r, c in dp.items() if ok[r & q]]
                    )
            dp = new
        p += 2 + H
        print(min(dp.values()))


main()
```

計算量：O(T × H × 4^W)

## 間違えやすいところ

- 白いマスを黒にすることはできません。

## 覚えておきたいこと

小さいマス目で、隣り合う行だけの条件は、**1行の形を状態にした DP**。
