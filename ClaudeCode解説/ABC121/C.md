# ABC121 C - Energy Drink Collector

[問題ページ](https://atcoder.jp/contests/abc121/tasks/abc121_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：貪欲法**

## 問題の要約

N 軒の店があり、i 軒目では1本 A_i 円のドリンクを B_i 本まで買えます。M 本買う最小の金額を求めてください。

- N, M ≤ 10^5

## 考え方

**安い店から順に**、買えるだけ買います。必要な本数に達したら終わりです。

## 小さい例で確認

入力
```text
3 5
4 2
1 3
9 10
```

出力
```text
11
```

1円で3本、4円で2本。3 + 8 = 11 です。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
shops = sorted(tuple(map(int, input().split())) for _ in range(N))

total = 0
for a, b in shops:
    buy = min(b, M)  # 残りの必要な本数まで
    total += a * buy
    M -= buy
print(total)
```

計算量：O(N log N)

## 間違えやすいところ

- 最後の店では、残りの必要な本数だけを買います。

## 覚えておきたいこと

同じ物なら、**安いものから**買う。
