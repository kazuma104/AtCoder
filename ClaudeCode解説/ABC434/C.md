# ABC434 C - Flapping Takahashi

[問題ページ](https://atcoder.jp/contests/abc434/tasks/abc434_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行ける高さの範囲を持つ**

## 問題の要約

高さ H から始めて、1秒に 1 まで上下できます（高さは 0 より大きい）。N 個の「時刻 t_i に、高さが l_i 以上 u_i 以下」という目標を、全部達成できますか（N の合計は 10^5 以下）。

## 考え方

「今いることができる高さの範囲」 `[low, high]` を持ちます。最初は `[H, H]` です。

- d 秒たつと、範囲は `[low − d, high + d]` に広がる
- 目標の時刻では、`[l, u]` と重なる部分だけが残る

重なる部分がなくなったら、達成できません。

目標はどれも l ≥ 1 で、途中で低い高さへ行く必要はない（高い方へ寄っておけばよい）ので、0 より大きいという条件は、いつも守れます。

## 小さい例で確認

入力
```text
2
2 5
3 1 4
5 6 8
1 5
2 8 9
```

出力
```text
Yes
No
```

1つ目は、[5,5] → [2,8] → [2,4] → [0,6] → [6,6] です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        N, H = data[p], data[p + 1]
        low = high = H
        now = 0
        ok = True
        for i in range(p + 2, p + 2 + 3 * N, 3):
            t, l, u = data[i], data[i + 1], data[i + 2]
            low = max(low - (t - now), l)
            high = min(high + (t - now), u)
            now = t
            if low > high:
                ok = False
                break
        p += 2 + 3 * N
        print("Yes" if ok else "No")


main()
```

計算量：O(N)

## 間違えやすいところ

- 範囲がなくなった後も、入力の読む場所は進めておきます。

## 覚えておきたいこと

「1秒に 1 まで動ける」問題は、**いることができる範囲**を広げて、切り取る。
