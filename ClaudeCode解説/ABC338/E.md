# ABC338 E - Chords

[問題ページ](https://atcoder.jp/contests/abc338/tasks/abc338_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：かっこの対応と同じ**

## 問題の要約

円周上の 2N 個の点を、N 本の弦で2つずつ結んでいます。交わる弦があるか判定してください。

- N ≤ 2×10^5

## 考え方

点を1から順に見て、弦の先に出てくる方を「開きかっこ」、後に出てくる方を「閉じかっこ」と考えます。

弦が交わらないのは、**かっこが正しく対応する**ときです。スタックを使って、

- 初めて見る弦なら、番号を積む
- 2回目なら、一番上が同じ弦かを確かめて取り除く。違えば、交わっている

とします。

## 小さい例で確認

入力
```text
3
1 3
4 2
5 6
```

出力
```text
Yes
```

点2で弦2を積んだ後、点3で弦1を閉じようとするので、交わります。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
chord = [0] * (2 * N)
for i in range(N):
    a, b = map(int, input().split())
    chord[a - 1] = chord[b - 1] = i
stack = []
opened = [False] * N
crossed = False
for i in chord:
    if not opened[i]:
        opened[i] = True
        stack.append(i)
    elif stack[-1] == i:
        stack.pop()
    else:
        crossed = True
        break
print("Yes" if crossed else "No")
```

計算量：O(N)

## 間違えやすいところ

- 全部の弦の組を調べると、O(N²) になります。

## 覚えておきたいこと

円の弦や区間が交わるかは、**かっこの対応（スタック）**で調べる。
