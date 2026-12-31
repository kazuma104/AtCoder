# ABC154 E - Almost Everywhere Zero

[問題ページ](https://atcoder.jp/contests/abc154/tasks/abc154_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：0でない数字を数える桁DP**

## 問題の要約

1〜N の整数で、0 でない数字がちょうど K 個あるものは何個ありますか。

- N < 10^100、K ≤ 3

## 考え方

上の桁から順に決める**桁DP**を行います。

`less[j]` を「すでに N より小さいと決まっていて、0 でない数字を j 個使った場合の数」とします。N と同じままの場合は1通りだけなので、使った個数 `same` だけを覚えます。

N の桁が d のとき、

- `less[j]` から：0 を選ぶ（個数はそのまま、1通り）、1〜9 を選ぶ（個数 +1、9通り）
- N と同じ状態から、d より小さい数字を選ぶ（d > 0 のとき）：0 を選べば `less[same]` に 1、1〜d−1 を選べば `less[same+1]` に `d−1` 加わる
- N と同じ状態のまま d を選ぶ：d が 0 でなければ `same` を +1

## 小さい例で確認

入力
```text
100
1
```

出力
```text
19
```

1〜9 の9個、10〜90 の9個、100 の1個です。

## コード

```python
N = input()
K = int(input())

less = [0] * (K + 2)  # less[K+1] は使わない分をためる場所
same = 0
for c in N:
    d = int(c)
    new = [0] * (K + 2)
    for j in range(K + 1):
        new[j] += less[j]
        new[j + 1] += less[j] * 9
    if d > 0:
        if same <= K:
            new[same] += 1  # 0 を選ぶ
            new[same + 1] += d - 1  # 1〜d-1 を選ぶ
        same += 1
    less = new
print(less[K] + (1 if same == K else 0))
```

計算量：O(N の桁数 × K)

## 間違えやすいところ

- 最後に、N 自身も条件を満たすかを確かめます。

## 覚えておきたいこと

「N 以下で、数字に条件がある数」は**桁DP**。
