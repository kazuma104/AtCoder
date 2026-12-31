# ABC135 C - City Savers

[問題ページ](https://atcoder.jp/contests/abc135/tasks/abc135_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：貪欲法**

## 問題の要約

N+1 個の街にモンスターがいます。i 番目の勇者は、街 i と街 i+1 のモンスターを合計 B_i 体まで倒せます。倒せる最大の数を求めてください。

- N ≤ 10^5

## 考え方

勇者を左から順に見ます。勇者 i は、**先に街 i** のモンスターを倒し、余った力で街 i+1 を倒すのが最善です。

街 i を後から倒せる勇者はもういませんが、街 i+1 は次の勇者も倒せるからです。

## 小さい例で確認

入力
```text
2
3 5 2
4 5
```

出力
```text
9
```

勇者1が 3+1、勇者2が 4+1 で、合計 9 体です。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

total = 0
for i in range(N):
    first = min(A[i], B[i])
    second = min(A[i + 1], B[i] - first)
    A[i + 1] -= second
    total += first + second
print(total)
```

計算量：O(N)

## 間違えやすいところ

- 街 i+1 から倒した分は、必ず A から引いておきます。

## 覚えておきたいこと

左から順に決めるときは、**今しかできないこと**を優先する。
