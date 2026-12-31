# ABC258 B - Number Box

[問題ページ](https://atcoder.jp/contests/abc258/tasks/abc258_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：始まりと方向を全部試す**

## 問題の要約

N×N のマス目に数字があり、上下と左右はつながっています。1 つのマスから 8 方向のどれかへ N − 1 回進み、通った数字を並べた整数の最大を求めてください。

- N ≤ 10

## 考え方

始まりは 100 通り、方向は 8 通りなので、全部試せます。マス目の外に出たら反対側に移るので、番号を N で割った余りにします。

どれも N 桁で同じ長さなので、文字列のまま `max` を取れます。

## 小さい例で確認

入力
```text
4
1161
1119
7111
1811
```

出力
```text
9786
```

9 から右下へ進みます。

## コード

```python
N = int(input())
A = [input() for _ in range(N)]
best = ""
for i in range(N):
    for j in range(N):
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx != 0 or dy != 0:
                    s = "".join(A[(i + dx * k) % N][(j + dy * k) % N] for k in range(N))
                    best = max(best, s)
print(best)
```

計算量：O(8 N³)

## 間違えやすいところ

- 動かない方向 (0, 0) を除きます。

## 覚えておきたいこと

はしがつながっているときは**番号の余り**。
