# ABC229 F - Make Bipartite

[問題ページ](https://atcoder.jp/contests/abc229/tasks/abc229_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：色を塗る輪のDP**

## 問題の要約

頂点 0 が、輪になった頂点 1〜N の全部とつながっています。辺をいくつか消して二部グラフにするとき、消す辺の重みの合計の最小値を求めてください。

- N ≤ 2×10^5

## 考え方

二部グラフとは、頂点を白と黒に塗って、**どの辺も違う色を結ぶ**ようにできるグラフです。だから、色の塗り方を決めれば、同じ色を結ぶ辺を消すことになります。

頂点 0 を白とします。頂点 i の色について、

- i が白 → A_i の辺を消す
- i と i+1 が同じ色 → B_i の辺を消す

`dp[色]` = 頂点 i まで塗ったときの最小の合計、として順に計算します。

輪なので、頂点 N と 1 の間の B_N もあります。そこで、**頂点 1 の色を先に決めて**、白の場合と黒の場合の2回 DP をします。最後に、頂点 N の色が頂点 1 と同じなら B_N を足します。

## 小さい例で確認

入力
```text
3
1 2 3
4 5 6
```

出力
```text
6
```

頂点1を白、2と3を黒にすると、A_1 + B_2 = 1+5 = 6 です。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
INF = 10**18
best = INF
for first in range(2):  # 頂点 1 の色（0 が白）
    white, black = (A[0], INF) if first == 0 else (INF, 0)
    for i in range(1, N):
        b = B[i - 1]
        white, black = min(white + b, black) + A[i], min(white, black + b)
    if first == 0:
        white += B[-1]
    else:
        black += B[-1]
    best = min(best, white, black)
print(best)
```

計算量：O(N)

## 間違えやすいところ

- 輪のつなぎ目の B_N を忘れないようにします。

## 覚えておきたいこと

輪の DP は、**最初の1つの状態を決めて**、直線の DP を何回か行う。
