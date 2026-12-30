# ABC138 F - Coincidence

[問題ページ](https://atcoder.jp/contests/abc138/tasks/abc138_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2進数の条件に言い換える桁DP**

## 問題の要約

`L ≤ x ≤ y ≤ R` で、`y を x で割った余り = y XOR x` となる組 (x, y) の個数を、10^9+7 で割った余りで求めてください。

- R ≤ 10^18

## 考え方

### 条件を言い換える

2進数で、一番上の 1 の位置をくらべます。

- **一番上の桁が違う**とき：XOR には y の一番上の桁が残るので、x より大きくなります。余りは x より小さいので、等しくなりません
- **一番上の桁が同じ**とき：y < 2x なので、余りは `y − x` です。これが XOR と等しいのは、引き算で繰り下がりがないとき、つまり **x が 1 の桁では必ず y も 1** のときです

### 桁DP

上の桁から (x の桁, y の桁) を決めます。選べるのは `(0,0), (0,1), (1,1)` の3つですが、最初に 1 が出る桁では必ず `(1,1)` です。

覚えておく状態は3つです。

- もう 1 が出たか
- x が今まで L と全く同じか（同じなら、L より小さい桁は選べない）
- y が今まで R と全く同じか（同じなら、R より大きい桁は選べない）

## 小さい例で確認

入力
```text
2 3
```

出力
```text
3
```

(2,2), (2,3), (3,3) の3組です。

## コード

```python
L, R = map(int, input().split())
MOD = 10**9 + 7

# 状態 = (もう 1 が出たか, x が L と同じか, y が R と同じか)
dp = {(False, True, True): 1}
for i in range(60, -1, -1):
    l = L >> i & 1
    r = R >> i & 1
    new = {}
    for (started, same_l, same_r), ways in dp.items():
        for a, b in ((0, 0), (0, 1), (1, 1)):
            if not started and a != b:  # 最初の 1 は (1, 1) だけ
                continue
            if same_l and a < l:  # x が L より小さくなる
                continue
            if same_r and b > r:  # y が R より大きくなる
                continue
            key = (started or a == 1, same_l and a == l, same_r and b == r)
            new[key] = (new.get(key, 0) + ways) % MOD
    dp = new
print(sum(ways for key, ways in dp.items() if key[0]) % MOD)
```

計算量：O(log R)

## 間違えやすいところ

- `x ≤ y` は、条件から自動的に成り立ちます。

## 覚えておきたいこと

余りと XOR の問題は、**2進数の桁ごとの条件**に言い換える。
