# ABC139 F - Engines

[問題ページ](https://atcoder.jp/contests/abc139/tasks/abc139_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：角度順の区間**

## 問題の要約

N 本のベクトルから好きなものを選んで足し、原点からの距離を最大にしてください。

- N ≤ 100

## 考え方

行き先の向きを1つ決めたとします。その向きに少しでも進めるベクトル（なす角が90度より小さいもの）を**全部使う**のが最善です。

そのようなベクトルは、角度の順に並べたとき、**連続した範囲**（輪になっている）になります。

だから、角度の順に並べ、始まりと長さを全部試します。`N × N` 通りで、足しながら調べればすぐに終わります。

## 小さい例で確認

入力
```text
3
0 10
5 -5
-5 -5
```

出力
```text
10.0
```

(0,10) だけを使うと 10。ほかの2つを使っても (0,−10) で 10 です。

## コード

```python
from math import atan2, sqrt

N = int(input())
engines = [tuple(map(int, input().split())) for _ in range(N)]
engines.sort(key=lambda e: atan2(e[1], e[0]))  # 角度の順

best = 0  # 距離の2乗
for start in range(N):
    X = Y = 0
    for k in range(N):
        x, y = engines[(start + k) % N]
        X += x
        Y += y
        best = max(best, X * X + Y * Y)
print(sqrt(best))
```

計算量：O(N²)

## 間違えやすいところ

- 角度は輪になっているので、最後から最初へつながる範囲も試します。

## 覚えておきたいこと

ベクトルを選んで長くするには、**角度順の連続した範囲**を試す。
