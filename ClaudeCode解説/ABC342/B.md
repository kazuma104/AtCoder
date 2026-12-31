# ABC342 B - Which is ahead?

[問題ページ](https://atcoder.jp/contests/abc342/tasks/abc342_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：場所をくらべる**

## 問題の要約

N 人が並んでいて、前から i 番目は人 P_i です。Q 回、人 A と人 B のうち、前にいる方の番号を答えてください。

- N, Q ≤ 100

## 考え方

人ごとに、何番目にいるかを記録しておきます。その値の小さい方が前の人です。

## 小さい例で確認

入力
```text
3
2 1 3
3
2 3
1 2
1 3
```

出力
```text
2
2
1
```

順番は 2, 1, 3 です。

## コード

```python
N = int(input())
P = list(map(int, input().split()))
pos = {p: i for i, p in enumerate(P)}
for _ in range(int(input())):
    a, b = map(int, input().split())
    print(a if pos[a] < pos[b] else b)
```

計算量：O(N + Q)

## 間違えやすいところ

- P は「場所 → 人」なので、「人 → 場所」の表に直します。

## 覚えておきたいこと

逆に引きたいときは、**逆の表を作っておく**。
