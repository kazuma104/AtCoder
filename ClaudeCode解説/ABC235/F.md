# ABC235 F - Variety of Digits

[問題ページ](https://atcoder.jp/contests/abc235/tasks/abc235_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：使った数字の集合を持つ桁DP**

## 問題の要約

1 以上 N 以下の整数のうち、数字 C_1, …, C_M を全部含むものの合計を求めてください（998244353 で割った余り）。

- N < 10^10000（最大1万桁）

## 考え方

上の桁から決めていく**桁 DP** です。

状態は「今までに使った、必要な数字の集合」（最大 `2^10` = 1024 通り）です。集合ごとに、

- `count` = N より小さいと決まった数の個数
- `total` = その数（途中まで）の合計

を持ちます。次に数字 d を付けると、数は `10 倍 + d` になるので、

```
新しい total += 10 × total + d × count
```

### 3つの場合を分ける

- すでに N より小さいもの → 0〜9 のどれでも付けられる
- ここまで N と同じもの（1つだけ）→ N の桁より小さい数字を付ければ、「小さい」に入る
- ここから始まるもの（前は全部 0）→ 1〜9 を付ける

1万桁 × 1024 × 10 = 約1億回なので、numpy で集合全部をまとめて計算します。集合 S になるのは、「すでに S で、S の中の数字（または必要でない数字）を付ける」か「S から d を除いた集合に d を付ける」ときです。

## 小さい例で確認

入力
```text
104 2
0 1
```

出力
```text
520
```

10, 100, 101, 102, 103, 104 の合計で 520 です。

## コード

```python
import numpy as np

line = input().split()
N = line[0]
M = int(line[1]) if len(line) > 1 else int(input())
C = list(map(int, input().split()))
MOD = 998244353
FULL = 1 << M
bit = [0] * 10  # 数字ごとのビット（必要でなければ 0）
for i, c in enumerate(C):
    bit[c] = 1 << i

# source[d] = 数字 d を付けて集合 s になる、前の集合（なければ番号 FULL）
sets = np.arange(FULL)
same = np.full((10, FULL), FULL)  # もう d を使っていた場合
less = np.full((10, FULL), FULL)  # 初めて d を使う場合
for d in range(10):
    if bit[d] == 0:
        same[d] = sets
    else:
        has = (sets & bit[d]) > 0
        same[d][has] = sets[has]
        less[d][has] = sets[has] ^ bit[d]
source = np.concatenate([same, less])
digit = np.concatenate([np.arange(10), np.arange(10)])

count = np.zeros(FULL + 1, dtype=np.int64)  # 最後の 1 個は、いつも 0
total = np.zeros(FULL + 1, dtype=np.int64)
tight_set = 0  # N と同じ数の、集合と値
tight_value = 0
for i, c in enumerate(map(int, N)):
    from_count = count[source]
    new_count = from_count.sum(axis=0) % MOD
    new_total = (total[source].sum(axis=0) % MOD * 10 + digit @ from_count) % MOD
    for d in range(10):
        if i > 0 and d > 0:  # ここから始まる
            new_count[bit[d]] += 1
            new_total[bit[d]] += d
        if d < c and (i > 0 or d > 0):  # N と同じものから、小さくなる
            s = tight_set | bit[d]
            new_count[s] += 1
            new_total[s] += (tight_value * 10 + d) % MOD
    count[:FULL] = new_count
    total[:FULL] = new_total
    tight_set |= bit[c]
    tight_value = (tight_value * 10 + c) % MOD

ans = int(total[FULL - 1])
if tight_set == FULL - 1:
    ans += tight_value
print(ans % MOD)
```

計算量：O(桁数 × 2^M × 10)

## 間違えやすいところ

- 先頭の余分な 0 は、「0 を使った」ことにはなりません。

## 覚えておきたいこと

合計を求める桁 DP は、**個数と合計を一緒に**持つ。
