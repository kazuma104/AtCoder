# ABC346 E - Paint

[問題ページ](https://atcoder.jp/contests/abc346/tasks/abc346_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最後の操作から逆に見る**

## 問題の要約

H×W のマス（最初は全部色 0）に、「A 行目を全部色 X に塗る」「A 列目を全部色 X に塗る」を M 回行います。最後に、それぞれの色のマスが何個あるかを答えてください。

- H, W, M ≤ 2×10^5

## 考え方

後から塗った色が残るので、**最後の操作から逆に**見ます。

逆から見て、ある行を塗る操作が出てきたら、その行のマスのうち、「まだ色が決まっていないもの」が、この色で決まります。その数は、`W − （もう出てきた列の数）` です。

同じ行がもう1度出てきたら、もう決まっているので飛ばします。列も同じです。

最後に残った、1度も塗られていないマスは、色 0 です。

## 小さい例で確認

入力
```text
3 4 4
1 2 5
2 4 0
1 3 3
1 3 2
```

出力
```text
3
0 5
2 4
5 3
```

3行目は全部 2、4列目の残りは 0、2行目の残りは 5 です。

## コード

```python
import sys
input = sys.stdin.readline

H, W, M = map(int, input().split())
operations = [tuple(map(int, input().split())) for _ in range(M)]
done = [None, [False] * (H + 1), [False] * (W + 1)]
rest = [None, H, W]  # まだ出てきていない行と列の数
count = [0] * 200001
for t, a, x in reversed(operations):
    if done[t][a]:
        continue
    done[t][a] = True
    count[x] += rest[3 - t]
    rest[t] -= 1
count[0] += rest[1] * rest[2]
colors = [(x, c) for x, c in enumerate(count) if c > 0]
print(len(colors))
for x, c in colors:
    print(x, c)
```

計算量：O(H + W + M)

## 間違えやすいところ

- 色 0 に塗る操作もあるので、残りのマスは、`count[0]` に足します。

## 覚えておきたいこと

上書きの問題は、**後ろから見て、最初に出てきたものだけ**を使う。
