# ABC282 B - Let's Get a Perfect Score

[問題ページ](https://atcoder.jp/contests/abc282/tasks/abc282_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2人の組を全部試す**

## 問題の要約

N 人が解ける問題（M 問、`o` が解ける）の表があります。2 人で全部の問題を解ける組の個数を求めてください。

- N, M ≤ 30

## 考え方

組は多くても 435 通りです。それぞれの組について、全部の問題で「どちらかが `o`」かを調べます。

## 小さい例で確認

入力
```text
3 3
oox
xxo
oxo
```

出力
```text
2
```

(1, 2) と (1, 3) です。

## コード

```python
from itertools import combinations

N, M = map(int, input().split())
S = [input() for _ in range(N)]
print(sum(all("o" in p for p in zip(a, b)) for a, b in combinations(S, 2)))
```

計算量：O(N² M)

## 間違えやすいところ

- 同じ組を 2 回数えないようにします。

## 覚えておきたいこと

「全部で〜」は `all`。
