# ABC465 E - Digit Circus

[問題ページ](https://atcoder.jp/contests/abc465/tasks/abc465_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：使った数字の集まりと、3 で割った余りの桁 DP**

## 問題の要約

1〜N の整数 x のうち、「3 の倍数」「3 を含む」「使われる数字がちょうど 3 種類」の3つの条件の、**ちょうど1つ**だけを満たすものの個数を、998244353 で割った余りで求めてください。

- N < 10^500

## 考え方

上の桁から決めていく**桁 DP** です。覚えておくのは、

- 3 で割った余り（桁の合計で分かる）
- 使った数字の集まり（3 を含むかも、種類の数も分かる）
- N と同じ所まで来ているか、もう小さくなったか

数字の集まりは `2^10` 通りですが、4 種類以上になったら、「3 を含むか」だけが大切です。そこで、4 種類以上のものは、まとめて2つの状態にします。すると、集まりの状態は 178 個で済みます。

### 進め方

1桁ごとに、

- もう小さくなった状態：0〜9 のどれでも付けられる
- N と同じ所まで来た状態（1つだけ）：N のその桁より小さい数字を付けると、小さくなった状態になる
- 新しく、ここから数を始める（上の桁は全部 0）：1〜9

次の状態は、先に全部計算して、表にしておきます。

## 小さい例で確認

入力
```text
20
```

出力
```text
6
```

6, 9, 12, 15, 18 と 13 です。3 は、2 つの条件を満たすのでだめです。

## コード

```python
def main():
    MOD = 998244353
    N = list(map(int, input().strip()))
    # 集まりの状態：3 種類以下はそのまま、4 種類以上は 2 つにまとめる
    BIG = 1 << 10

    def small(s):
        if bin(s).count("1") <= 3:
            return s
        return BIG + (s >> 3 & 1)

    sets = [s for s in range(1, 1 << 10) if bin(s).count("1") <= 3] + [BIG, BIG + 1]
    index = {s: i for i, s in enumerate(sets)}
    step = []  # step[状態 * 3 + 余り] = 数字 0 〜 9 での次の番号
    for s in sets:
        for r in range(3):
            line = []
            for d in range(10):
                if s < BIG:
                    t = small(s | 1 << d)
                else:
                    t = s | (d == 3)
                line.append(index[t] * 3 + (r + d) % 3)
            step.append(line)
    size = len(step)
    loose = [0] * size  # もう小さくなったもの
    tight = -1  # N と同じもの
    for k, x in enumerate(N):
        new = [0] * size
        for i in range(size):
            c = loose[i]
            if c:
                for j in step[i]:
                    new[j] += c
        if k == 0:
            for d in range(1, x):
                new[index[1 << d] * 3 + d % 3] += 1
            tight = index[1 << x] * 3 + x % 3
        else:
            for d in range(x):
                new[step[tight][d]] += 1
            tight = step[tight][x]
            for d in range(1, 10):  # ここから数を始める
                new[index[1 << d] * 3 + d % 3] += 1
        loose = [c % MOD for c in new]
    loose[tight] += 1
    ans = 0
    for i, c in enumerate(loose):
        s = sets[i // 3]
        three = i % 3 == 0
        has = bool(s & 1 << 3) if s < BIG else s == BIG + 1
        kinds = s < BIG and bin(s).count("1") == 3
        if three + has + kinds == 1:
            ans += c
    print(ans % MOD)


main()
```

計算量：O(桁数 × 178 × 3 × 10)

## 間違えやすいところ

- 先頭の 0 は、使った数字に入りません。

## 覚えておきたいこと

桁 DP の状態は、**条件の判定に必要な分だけ**にまとめる。
