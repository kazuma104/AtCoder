# ABC329 D - Election Quick Report

[問題ページ](https://atcoder.jp/contests/abc329/tasks/abc329_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：今の当選者と、1票増えた人だけをくらべる**

## 問題の要約

M 票を1票ずつ開票します。1票ごとに、その時点で一番得票の多い候補者（同じなら番号の小さい方）を答えてください。

- N, M ≤ 2×10^5

## 考え方

1票開けると、得票数が変わるのは**1人だけ**です。だから、今の当選者が替わるとしたら、その人になるときだけです。

票が増えた人 a と、今の当選者 w をくらべて、

- a の得票の方が多い → a が当選者
- 同じ得票で、a の番号の方が小さい → a が当選者

とします。1票につき O(1) です。

## 小さい例で確認

入力
```text
3 7
1 2 2 3 1 3 3
```

出力
```text
1
1
2
2
1
1
3
```

4票目では 1, 2, 1 票なので、候補者2です。

## コード

```python
N, M = map(int, input().split())
A = list(map(int, input().split()))
count = [0] * (N + 1)
winner = 0
for a in A:
    count[a] += 1
    if count[a] > count[winner] or (count[a] == count[winner] and a < winner):
        winner = a
    print(winner)
```

計算量：O(N + M)

## 間違えやすいところ

- 毎回 `max(count)` を計算すると、`N × M` で間に合いません。

## 覚えておきたいこと

1つだけ変わるときは、**変わったものと今の1位**だけをくらべる。
