# ABC477 D - Masking Tape

[問題ページ](https://atcoder.jp/contests/abc477/tasks/abc477_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：タイルを置くときと最後にだけ、色を確かめる**

## 問題の要約

N 個のマス（最初は色 a）に、「マス X のタイルを、置く / 取り除く」「タイルのない全部のマスを、色 C にする」を、合わせて Q 回行います。最後の、全部のマスの色を求めてください。

- N, Q ≤ 3×10^5

## 考え方

塗るたびに、全部のマスを変えると間に合いません。そこで、マスの色は、**必要なときだけ**決めます。

全体で、「最後に塗った色」と「最後に塗った時刻」だけを持ちます。

- **タイルを置くとき**：そのマスのタイルがなかった間に、1回でも塗っていれば、マスの色は「最後に塗った色」。その後は、タイルを取るまで変わらない
- **タイルを取り除くとき**：取り除いた時刻を記録する
- **最後**：タイルのないマスを、「置くとき」と同じように決める

## 小さい例で確認

入力
```text
3 5
1 2
2 b
1 2
1 1
2 c
```

出力
```text
bcc
```

マス 1 は b になった後、タイルが置かれます。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    N, Q = int(data[0]), int(data[1])
    color = ["a"] * N
    opened = [0] * N  # タイルがなくなった時刻（タイルがあれば -1）
    last, last_time = "a", -1
    for q in range(1, Q + 1):
        x = data[2 * q + 1]
        if data[2 * q] == "2":
            last, last_time = x, q
            continue
        x = int(x) - 1
        if opened[x] >= 0:
            if last_time > opened[x]:
                color[x] = last
            opened[x] = -1
        else:
            opened[x] = q
    for x in range(N):
        if 0 <= opened[x] < last_time:
            color[x] = last
    print("".join(color))


main()
```

計算量：O(N + Q)

## 間違えやすいところ

- タイルを取り除いただけでは、色は変わりません。次に塗ったときに変わります。

## 覚えておきたいこと

全体への上書きは、**最後の1回だけを覚え、必要になったときに反映**する。
