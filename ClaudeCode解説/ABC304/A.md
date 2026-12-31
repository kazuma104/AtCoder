# ABC304 A - First Player

[問題ページ](https://atcoder.jp/contests/abc304/tasks/abc304_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：始まりを変えて1周する**

## 問題の要約

円の形に座った N 人の名前と年齢があります。一番若い人から、順に全員の名前を出力してください。

## 考え方

一番若い人の番号 k を探し、`(k + i) % N` 番の人を i = 0 から順に出力します。

## 小さい例で確認

入力
```text
5
alice 31
bob 41
carol 5
dave 92
ellen 65
```

出力
```text
carol
dave
ellen
alice
bob
```

carol から始めて 1 周します。

## コード

```python
N = int(input())
P = [input().split() for _ in range(N)]
k = min(range(N), key=lambda i: int(P[i][1]))
for i in range(N):
    print(P[(k + i) % N][0])
```

計算量：O(N)

## 間違えやすいところ

- 年齢を文字列のままくらべると、`"5"` が `"31"` より大きくなります。

## 覚えておきたいこと

円の順番は**余り**で 1 周する。
