# ABC229 C - Cheese

[問題ページ](https://atcoder.jp/contests/abc229/tasks/abc229_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：おいしい順に使う**

## 問題の要約

N 種類のチーズがあり、1g あたりのおいしさは A_i、量は B_i g です。合計 W g まで使えるとき、おいしさの合計の最大値を求めてください。

- N ≤ 3×10^5

## 考え方

1g ずつ自由に使えるので、**おいしさの大きい順**に使えるだけ使うのが最善です。残りの重さが少なくなったら、その分だけ使います。

## 小さい例で確認

入力
```text
2 4
3 1
2 5
```

出力
```text
9
```

3 のチーズを1g、2 のチーズを3g で 3+6 = 9 です。

## コード

```python
import sys
input = sys.stdin.readline

N, W = map(int, input().split())
cheese = [tuple(map(int, input().split())) for _ in range(N)]
cheese.sort(reverse=True)
total = 0
for a, b in cheese:
    use = min(b, W)
    total += a * use
    W -= use
print(total)
```

計算量：O(N log N)

## 間違えやすいところ

- 丸ごと使うか使わないかの問題（ナップサック問題）とは違い、一部だけ使えるので貪欲法で解けます。

## 覚えておきたいこと

**分けて使える**なら、1つあたりの価値が大きい順。
