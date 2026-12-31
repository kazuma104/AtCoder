# ABC261 C - NewFolder(1)

[問題ページ](https://atcoder.jp/contests/abc261/tasks/abc261_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：出てきた回数を辞書で数える**

## 問題の要約

文字列を順に読み、初めてならそのまま、前に X 回出てきていれば `文字列(X)` と出力してください。

- N ≤ 2×10^5

## 考え方

文字列ごとに「今まで何回出てきたか」を、辞書 `count` に入れておきます。辞書は、文字列からすぐに回数を引けるので、1つあたり O(1) です。

出力した後に、回数を1増やします。

## 小さい例で確認

入力
```text
3
ab
ab
c
```

出力
```text
ab
ab(1)
c
```

2回目の ab の前に、1回出てきています。

## コード

```python
import sys
input = sys.stdin.readline

count = {}
for _ in range(int(input())):
    s = input().strip()
    x = count.get(s, 0)
    print(s if x == 0 else f"{s}({x})")
    count[s] = x + 1
```

計算量：O(N)

## 間違えやすいところ

- 毎回リストの中を全部探すと、O(N²) で間に合いません。

## 覚えておきたいこと

「今までに何回出たか」は、**辞書で数える**。
