# ABC247 G - Dream Team

[問題ページ](https://atcoder.jp/contests/abc247/tasks/abc247_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1人ずつ増やす最小費用流**

## 問題の要約

N 人の大学 A_i、得意分野 B_i、強さ C_i があります。大学も分野も全員違うチームを作るとき、人数 i = 1, 2, …, 最大人数 ごとに、強さの合計の最大値を求めてください。

- N ≤ 30000、A, B ≤ 150

## 考え方

大学を左、分野を右に並べ、人を「大学と分野を結ぶ線」と考えると、**二部マッチング**です。同じ大学・同じ分野の人は、一番強い人だけ残せば十分です。

### 1人ずつ増やす

i 人のときの一番良い組から、「増加道」を1本使うと、i+1 人の一番良い組になることが知られています（**最小費用流**）。

増加道は、使っていない大学から始めて、

- 大学 a → 分野 b：線 (a, b) を加える（+C）
- 分野 b → 今の相手の大学 a'：線 (a', b) をやめる（−C）

と進み、使っていない分野で終わる道です。合計が最大になる道を、**ベルマン・フォード法**（変わらなくなるまで更新）で求めます。

`分野の値 = max(大学の値 + C)` の計算は、numpy で表をまとめて処理します。

## 小さい例で確認

入力
```text
3
1 1 5
1 2 4
2 1 3
```

出力
```text
2
5
7
```

1人なら 5、2人なら 4 + 3 = 7 です。

## コード

```python
import sys
import numpy as np


def main():
    data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)[1:].reshape(-1, 3)
    SIZE = 150
    BAD = -10**15
    W = np.full((SIZE, SIZE), BAD, dtype=np.int64)  # 大学と分野ごとの一番強い人
    np.maximum.at(W, (data[:, 0] - 1, data[:, 1] - 1), data[:, 2])

    partner_a = [-1] * SIZE  # 大学の相手の分野
    partner_b = [-1] * SIZE  # 分野の相手の大学
    total = 0
    answers = []
    index = np.arange(SIZE)
    while True:
        da = np.array([0 if p < 0 else BAD for p in partner_a], dtype=np.int64)
        db = np.full(SIZE, BAD, dtype=np.int64)
        before = np.full(SIZE, -1)  # 分野 b に、どの大学から来たか
        while True:
            table = da[:, None] + W
            best_a = table.argmax(axis=0)
            value = table[best_a, index]
            better = value > db
            if not better.any():
                break
            db = np.where(better, value, db)
            before = np.where(better, best_a, before)
            for b in np.nonzero(better)[0].tolist():
                a = partner_b[b]
                if a >= 0:
                    da[a] = max(da[a], db[b] - W[a, b])
        # 使っていない分野の中で、一番良いもの
        goal = -1
        for b in range(SIZE):
            if partner_b[b] < 0 and db[b] > BAD // 10 and (goal < 0 or db[b] > db[goal]):
                goal = b
        if goal < 0:
            break
        total += int(db[goal])
        answers.append(total)
        b = goal
        while b >= 0:  # 道をもどりながら、相手を変える
            a = int(before[b])
            following = partner_a[a]
            partner_a[a] = b
            partner_b[b] = a
            b = following
    print(len(answers))
    print(*answers, sep="\n")


main()
```

計算量：O(人数 × 道の長さ × 150²)

## 間違えやすいところ

- 強い人から順に選ぶだけでは、最大になりません（線のつなぎかえが必要）。
- 人数を増やすと、合計が**減る**こともあります。それでも最大人数まで続けます。

## 覚えておきたいこと

「i 個選ぶときの最大」を全部の i で求めるには、**最小費用流を1ずつ**流す。
