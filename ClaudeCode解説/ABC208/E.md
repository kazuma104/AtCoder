# ABC208 E - Digit Products

[問題ページ](https://atcoder.jp/contests/abc208/tasks/abc208_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：積の種類は少ない**

## 問題の要約

1〜N の整数のうち、全部の桁の数字の積が K 以下のものは何個ですか。

- N ≤ 10^18、K ≤ 10^9

## 考え方

上の桁から決める**桁 DP**です。覚えるのは「今までの積」です。

積は大きくなりますが、実際に出てくる積は `2, 3, 5, 7` だけを掛けた数なので、10^9 以下では**約5000種類**しかありません。K を超えた積は、全部まとめて `K + 1` として扱います（後で 0 を掛ければ 0 になる）。

- N の上の桁と同じもの：1つだけなので別に持つ
- もう N より小さいと決まったもの：`辞書[積] = 個数`

この桁から数が始まるもの（それまでが全部 0）も、忘れずに加えます。

## 小さい例で確認

入力
```text
13 2
```

出力
```text
5
```

1, 2, 10, 11, 12 の5個です。

## コード

```python
N, K = input().split()
K = int(K)

dp = {}  # N より小さいと決まった数の、積 → 個数
same = 1  # N と同じ部分の積
for i, c in enumerate(N):
    top = int(c)
    new = {}
    for product, count in dp.items():
        for d in range(10):
            p = min(product * d, K + 1)
            new[p] = new.get(p, 0) + count
    if i > 0:  # この桁から始まる
        for d in range(1, 10):
            p = min(d, K + 1)
            new[p] = new.get(p, 0) + 1
    for d in range(1 if i == 0 else 0, top):  # ここで N より小さくなる
        p = min(same * d, K + 1)
        new[p] = new.get(p, 0) + 1
    same = min(same * top, K + 1)
    dp = new

ans = sum(count for product, count in dp.items() if product <= K)
print(ans + (same <= K))
```

計算量：O(桁数 × 積の種類 × 10)

## 間違えやすいところ

- K を超えた積も、後で 0 が出てくれば条件を満たすので、捨ててはいけません。

## 覚えておきたいこと

状態が多そうでも、**実際に出てくる種類は少ない**ことがある。
