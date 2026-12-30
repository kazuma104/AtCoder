# ABC274 D - Robot Arms 2

[問題ページ](https://atcoder.jp/contests/abc274/tasks/abc274_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：横と縦を別々に考える**

## 問題の要約

原点から始めて、長さ A_1, A_2, …, A_N の線を、毎回90度曲がりながらつなげます。最初は x のプラスの向きです。最後の点を (x, y) にできるか判定してください。

- N ≤ 1000、A_i ≤ 10

## 考え方

毎回90度曲がるので、奇数番目の線は**横**、偶数番目の線は**縦**です。それぞれ、プラスとマイナスの向きを自由に選べます（最初の線だけは、x のプラスと決まっている）。

だから、x と y は**別々に**考えられます。

- x：A_1 から始めて、A_3, A_5, … をそれぞれ足すか引くかして、x にできるか
- y：0 から始めて、A_2, A_4, … をそれぞれ足すか引くかして、y にできるか

できる値の**集合**を、1つずつ更新していきます。値は −10000〜10000 しかないので、集合は大きくなりません。

## 小さい例で確認

入力
```text
3 -1 1
2 1 3
```

出力
```text
Yes
```

x は 2 − 3 = −1、y は +1 です。

## コード

```python
N, x, y = map(int, input().split())
A = list(map(int, input().split()))


def possible(start, lengths, goal):
    now = {start}
    for a in lengths:
        now = {p + a for p in now} | {p - a for p in now}
    return goal in now


ok = possible(A[0], A[2::2], x) and possible(0, A[1::2], y)
print("Yes" if ok else "No")
```

計算量：O(N × 値の範囲)

## 間違えやすいところ

- 最初の線の向きは決まっています。A_1 は必ず足します。

## 覚えておきたいこと

横と縦が混ざらないなら、**別々の問題に分ける**。
