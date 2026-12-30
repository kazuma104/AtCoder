# ABC139 C - Lower

[問題ページ](https://atcoder.jp/contests/abc139/tasks/abc139_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：連続の長さ**

## 問題の要約

N 個のマスが並んでいます。右隣の高さが今の高さ以下である限り、右へ進みます。最大で何回進めますか。

## 考え方

左から順に「続けて進めている回数」を数えます。

- 次のマスが今の高さ以下 → +1
- 高くなる → 0 に戻す

途中の最大値が答えです。

## 小さい例で確認

入力
```text
5
10 4 8 7 3
```

出力
```text
2
```

8 → 7 → 3 の2回です。

## コード

```python
N = int(input())
H = list(map(int, input().split()))
best = now = 0
for i in range(N - 1):
    if H[i + 1] <= H[i]:
        now += 1
        best = max(best, now)
    else:
        now = 0
print(best)
```

計算量：O(N)

## 間違えやすいところ

- 数えるのはマスの数ではなく、移動の回数です。

## 覚えておきたいこと

「連続する長さ」は、**続いたら +1、切れたら 0**。
