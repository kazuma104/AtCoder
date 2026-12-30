# ABC127 C - Prison

[問題ページ](https://atcoder.jp/contests/abc127/tasks/abc127_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：区間の共通部分**

## 問題の要約

カード 1〜N と M 個のゲートがあります。ゲート i は、番号が L_i 以上 R_i 以下のカードで通れます。1枚で全部のゲートを通れるカードは何枚ありますか。

## 考え方

全部のゲートを通るには、カードの番号 x が、全部の i で `L_i ≤ x ≤ R_i` を満たす必要があります。

これは、`L の最大 ≤ x ≤ R の最小` と同じです。

個数は `R の最小 − L の最大 + 1` で、マイナスなら 0 です。

## 小さい例で確認

入力
```text
5 2
1 4
3 5
```

出力
```text
2
```

L の最大は 3、R の最小は 4 なので、3 と 4 の2枚です。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
low, high = 1, N
for _ in range(M):
    L, R = map(int, input().split())
    low = max(low, L)
    high = min(high, R)
print(max(0, high - low + 1))
```

計算量：O(M)

## 間違えやすいところ

- 共通部分がないとき、マイナスのまま出力しないようにします。

## 覚えておきたいこと

区間の共通部分は「**左端の最大 〜 右端の最小**」。
