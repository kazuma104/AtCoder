# ABC442 B - Music Player

[問題ページ](https://atcoder.jp/contests/abc442/tasks/abc442_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：音量と再生中かを持つ**

## 問題の要約

音量は 0、曲は停止中で始まります。Q 回の操作（1 は音量 +1、2 は音量 −1（0 なら何もしない）、3 は再生と停止の切りかえ）のたびに、音量 3 以上で再生中なら `Yes`、違えば `No` を出力してください。

- Q ≤ 2 × 10^5

## 考え方

音量と、再生中かの印の 2 つを持って、操作の通りに変えます。

## 小さい例で確認

入力
```text
5
1
1
1
3
2
```

出力
```text
No
No
No
Yes
No
```

4 回目で音量 3 で再生中になります。

## コード

```python
import sys

data = sys.stdin.read().split()
v = 0
play = False
out = []
for a in data[1:]:
    if a == "1":
        v += 1
    elif a == "2":
        v = max(0, v - 1)
    else:
        play = not play
    out.append("Yes" if v >= 3 and play else "No")
print("\n".join(out))
```

計算量：O(Q)

## 間違えやすいところ

- 音量は 0 より小さくなりません。

## 覚えておきたいこと

出力が多いときは、**リストにためて最後にまとめて**出す。
