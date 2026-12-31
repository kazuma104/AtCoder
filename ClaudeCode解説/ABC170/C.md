# ABC170 C - Forbidden List

[問題ページ](https://atcoder.jp/contests/abc170/tasks/abc170_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：近い順に調べる**

## 問題の要約

整数 X に一番近い、リスト p に**含まれない**整数を求めてください。同じ近さなら小さい方です。

## 考え方

X との差が 0, 1, 2, ... の順に調べます。

差 d のとき、先に `X − d`（小さい方）、次に `X + d` を調べ、含まれないものが見つかったら、それが答えです。

p は最大100個なので、すぐに見つかります。

## 小さい例で確認

入力
```text
6 3
5 6 7
```

出力
```text
4
```

6, 5, 7 はあり、4 はありません。

## コード

```python
X, N = map(int, input().split())
p = set(map(int, input().split())) if N > 0 else set()
d = 0
while True:
    if X - d not in p:
        print(X - d)
        break
    if X + d not in p:
        print(X + d)
        break
    d += 1
```

計算量：O(N)

## 間違えやすいところ

- N = 0 のとき、2行目は空です。答えは 0 や 101 のように、1〜100 の外になることもあります。

## 覚えておきたいこと

「一番近いもの」は、**近い順に試す**。
