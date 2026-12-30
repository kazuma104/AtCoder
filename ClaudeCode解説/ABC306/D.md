# ABC306 D - Poisonous Full-Course

[問題ページ](https://atcoder.jp/contests/abc306/tasks/abc306_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：お腹の状態を2つに分ける**

## 問題の要約

N 品の料理が順に出ます。毒入り（X=1）を食べるとお腹を壊し、壊しているときにまた毒入りを食べると死にます。解毒剤入り（X=0）を食べると治ります。食べるか下げてもらうかを選び、生きて帰るときの、おいしさの合計の最大値を求めてください。

- N ≤ 3×10^5

## 考え方

覚えておくのは、「今、お腹を壊しているか」だけです。

- `good` = 壊していないときの、合計の最大
- `bad` = 壊しているときの、合計の最大

料理が来るたびに更新します（食べない場合は、そのまま）。

- 解毒剤入り（おいしさ y）：食べると、どちらの状態からでも good になる
  `good = max(good, good + y, bad + y)`
- 毒入り：good のときだけ食べられて、bad になる
  `bad = max(bad, good + y)`

## 小さい例で確認

入力
```text
5
1 100
1 300
0 -200
1 500
1 300
```

出力
```text
600
```

300 を食べ、−200 で治して、500 を食べます。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
good, bad = 0, -10**18
for _ in range(N):
    x, y = map(int, input().split())
    if x == 0:
        good = max(good, good + y, bad + y)
    else:
        bad = max(bad, good + y)
print(max(good, bad))
```

計算量：O(N)

## 間違えやすいところ

- おいしさはマイナスのこともあります。それでも、治すために食べた方がよいことがあります。

## 覚えておきたいこと

選択によって変わる状態が2つなら、**2つの最大値**を持つ DP。
