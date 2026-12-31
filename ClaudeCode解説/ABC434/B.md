# ABC434 B - Bird Watching

[問題ページ](https://atcoder.jp/contests/abc434/tasks/abc434_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：種類ごとに合計と個数**

## 問題の要約

N 羽の鳥の種類 A_i と大きさ B_i があります。種類 1〜M の、大きさの平均を求めてください。

## 考え方

種類ごとに、合計と個数を持ちます。最後に割れば平均です。

## 小さい例で確認

入力
```text
3 2
1 4
2 10
1 5
```

出力
```text
4.5
10
```

種類 1 は 9 ÷ 2 です。

## コード

```python
N, M = map(int, input().split())
total = [0] * (M + 1)
cnt = [0] * (M + 1)
for _ in range(N):
    a, b = map(int, input().split())
    total[a] += b
    cnt[a] += 1
for k in range(1, M + 1):
    print(total[k] / cnt[k])
```

計算量：O(N + M)

## 間違えやすいところ

- 整数の割り算 `//` を使うと、小数が消えてしまいます。

## 覚えておきたいこと

グループの平均は、**合計と個数を別に持つ**。
