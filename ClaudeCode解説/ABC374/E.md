# ABC374 E - Sensor Optimization Dilemma 2

[問題ページ](https://atcoder.jp/contests/abc374/tasks/abc374_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：効率の悪い方の機械は、少ししか使わない**

## 問題の要約

N 個の工程があり、それぞれに2種類の機械（1日 A_i 個で P_i 円、B_i 個で Q_i 円）を何台でも買えます。予算 X 円で、全部の工程で W 個以上処理できる、最大の W を求めてください。

- N ≤ 100、A, B ≤ 100、X ≤ 10^7

## 考え方

W が大きいほどお金がかかるので、W を**二分探索**します。W を決めたら、工程ごとに、W 個以上処理する最小の金額を求めて、合計します。

### 1つの工程の最小の金額

機械 S を B 台買うのと、機械 T を A 台買うのは、どちらも `A × B` 個分です。だから、この2つのうち高い方は、安い方に取りかえられます。つまり、

- S が B 台未満（残りは T）
- T が A 台未満（残りは S）

のどちらかの中に、最小があります。台数は 100 以下なので、全部試します。残りの台数は、足りない分を割り算（切り上げ）で求めます。

100 工程 × 200 通り × 二分探索 30 回 = 60万回です。

W の最大は、`X × 100 ÷ 1` 以下です。

## 小さい例で確認

入力
```text
3 22
2 5 3 6
1 1 3 3
1 3 2 4
```

出力
```text
4
```

公式の例と同じです。

## コード

```python
N, X = map(int, input().split())
process = [tuple(map(int, input().split())) for _ in range(N)]


def cost(W):
    total = 0
    for a, p, b, q in process:
        best = 1 << 60
        for i in range(b + 1):  # S を i 台
            rest = max(0, W - i * a)
            best = min(best, i * p + (rest + b - 1) // b * q)
            if rest == 0:
                break
        for i in range(a + 1):  # T を i 台
            rest = max(0, W - i * b)
            best = min(best, i * q + (rest + a - 1) // a * p)
            if rest == 0:
                break
        total += best
        if total > X:
            break
    return total


ok, ng = 0, 200 * X + 1
while ng - ok > 1:
    W = (ok + ng) // 2
    if cost(W) <= X:
        ok = W
    else:
        ng = W
print(ok)
```

計算量：O(N (A + B) log X)

## 間違えやすいところ

- 1個あたりが安い方だけを買うと、最後の余りで損をすることがあります。

## 覚えておきたいこと

「W 以上にできるか」は**二分探索**。2種類の組み合わせは、**片方を少ない台数だけ**試せばよい。
