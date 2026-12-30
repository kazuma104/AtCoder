# ABC315 C - Flavors

[問題ページ](https://atcoder.jp/contests/abc315/tasks/abc315_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：違う味と同じ味に分けて考える**

## 問題の要約

味 F_i、美味しさ S_i のアイスが N 個あります。2個食べるとき、味が違えば `s + t`、同じなら `s + t/2`（s ≥ t）が満足度です。最大を求めてください。

- N ≤ 3×10^5

## 考え方

一番美味しいアイスは、必ず食べるとしてよいです（ほかの2個を選んでいるなら、片方を一番美味しいものに替えても、悪くならない組が必ずある）。

それよりも、2つの場合を別々に考えると簡単です。

- **同じ味**：味ごとに、一番と二番を選んで `s + t/2`
- **違う味**：味ごとの一番だけを集めて、その中の上位2つの和

両方の最大が答えです。

## 小さい例で確認

入力
```text
4
1 4
2 10
2 8
3 6
```

出力
```text
16
```

10 + 6 = 16、同じ味なら 10 + 4 = 14 です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
first = [0] * (N + 1)  # 味ごとの一番
second = [0] * (N + 1)  # 味ごとの二番
for _ in range(N):
    f, s = map(int, input().split())
    if s > first[f]:
        first[f], second[f] = s, first[f]
    elif s > second[f]:
        second[f] = s
same = max(a + b // 2 for a, b in zip(first, second))
best = sorted(first, reverse=True)
print(max(same, best[0] + best[1]))
```

計算量：O(N log N)

## 間違えやすいところ

- 全部同じ味のとき、「違う味」の計算は1個だけの値になりますが、同じ味の方がそれ以上なので問題ありません。

## 覚えておきたいこと

条件で式が変わるときは、**場合ごとの最大を求めて、大きい方**を取る。
