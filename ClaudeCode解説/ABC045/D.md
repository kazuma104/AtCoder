# ABC045 D - すぬけ君の塗り絵

[問題ページ](https://atcoder.jp/contests/abc045/tasks/arc061_b) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：必要な場所だけ数える**

## 問題の要約

H×W の白いマスのうち、N マスを黒く塗りました。3×3 の正方形について、黒が j 個（j = 0〜9）あるものの個数を、それぞれ求めてください。

- H, W ≤ 10^9、N ≤ 10^5

## 考え方

### 黒の側から考える

3×3 の正方形は最大 10^18 個もあり、全部は調べられません。でも、黒を含むものは少ししかありません。

黒いマスを1つ塗ると、それを含む 3×3 の正方形は**最大9個**です。黒ごとに、その9個に +1 していけば、それぞれの黒の個数が分かります。触るのは最大 9×10^5 個で済みます。

正方形は左上のマスで区別し、辞書 `Counter` で数えます。

### 黒が 0 個の正方形

正方形の総数は `(H−2) × (W−2)` 個です。そこから、辞書に出てきた正方形の数を引けば求まります。

## 小さい例で確認

入力
```text
3 4 2
1 1
2 3
```

出力
```text
0
1
1
0
0
0
0
0
0
0
```

正方形は2つです。左のものは黒を2個、右のものは黒を1個含みます。

## コード

```python
import sys
from collections import Counter
input = sys.stdin.readline

H, W, N = map(int, input().split())
black = Counter()  # black[左上のマス] = 黒の個数
for _ in range(N):
    a, b = map(int, input().split())
    # (a, b) を含む 3×3 の左上は、最大9通り
    for i in range(max(1, a - 2), min(H - 2, a) + 1):
        for j in range(max(1, b - 2), min(W - 2, b) + 1):
            black[(i, j)] += 1

ans = [0] * 10
for count in black.values():
    ans[count] += 1
ans[0] = (H - 2) * (W - 2) - len(black)
print("\n".join(map(str, ans)))
```

計算量：O(9N)

## 間違えやすいところ

- 盤からはみ出す正方形を数えないように、左上の範囲を 1〜H−2、1〜W−2 に制限します。

## 覚えておきたいこと

ほとんどが 0 のときは、**変化する所だけ辞書で**数える。
