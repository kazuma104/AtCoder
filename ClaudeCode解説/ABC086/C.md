# ABC086 C - Traveling

[問題ページ](https://atcoder.jp/contests/abc086/tasks/arc089_a) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：距離と偶奇**

## 問題の要約

時刻0に (0,0) を出発し、1秒ごとに上下左右へ必ず1マス動きます。時刻 t_i に (x_i, y_i) にいる計画が、全部実行できるか判定してください。

- N ≤ 10^5

## 考え方

1つ前の予定からの、時間の差を dt、距離（|x の差| + |y の差|）を d とします。条件は2つです。

- **d ≤ dt**：間に合う
- **d と dt の偶奇が同じ**：余った時間は、行って戻る（2秒）ことで使えます。その場にとどまれないので、余りは偶数でないといけません

全部の区間で成り立てば `Yes` です。

## 小さい例で確認

入力
```text
2
3 1 2
5 1 1
```

出力
```text
No
```

最初は 3 秒で距離 3 なので可能。次は 2 秒で距離 1 なので、偶奇が違って不可能です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
t0, x0, y0 = 0, 0, 0
ok = True
for _ in range(N):
    t, x, y = map(int, input().split())
    dt = t - t0
    d = abs(x - x0) + abs(y - y0)
    if d > dt or d % 2 != dt % 2:
        ok = False
    t0, x0, y0 = t, x, y
print("Yes" if ok else "No")
```

計算量：O(N)

## 間違えやすいところ

- 間に合うかどうかだけを調べて、偶奇を忘れやすいです。

## 覚えておきたいこと

「必ず動く」移動では、**偶奇**が合うかを調べる。
