# ABC092 A - Traveling Budget

[問題ページ](https://atcoder.jp/contests/abc092/tasks/abc092_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：別々に安い方を選ぶ**

## 問題の要約

電車は A 円か B 円、バスは C 円か D 円です。合計の最小を求めてください。

## 考え方

電車とバスは関係ないので、それぞれ安い方を選んで足します。

## 小さい例で確認

入力
```text
600
300
220
420
```

出力
```text
520
```

300 + 220 です。

## コード

```python
A = int(input())
B = int(input())
C = int(input())
D = int(input())
print(min(A, B) + min(C, D))
```

計算量：O(1)

## 間違えやすいところ

- 4 つの中の小さい 2 つではありません。

## 覚えておきたいこと

関係のない選び方は、**別々に最小**にする。
