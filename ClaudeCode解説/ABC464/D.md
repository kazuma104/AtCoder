# ABC464 D - Celester

[問題ページ](https://atcoder.jp/contests/abc464/tasks/abc464_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前の日の天気を状態にした DP**

## 問題の要約

N 日間の天気（S か R）があります。日 i の天気を変えると、嬉しさが X_i 減ります。最後に、日 i が雨で日 i + 1 が晴れなら、嬉しさが Y_i 増えます。嬉しさの最大を求めてください（N の合計は 2×10^5 以下）。

## 考え方

日 i の嬉しさに関係するのは、日 i と日 i + 1 の天気だけです。だから、「今日の天気」だけを覚えて、左から DP します。

- `sun` = 今日が晴れのときの、今までの最大
- `rain` = 今日が雨のときの、今までの最大

次の日は、

```
新しい sun  = max(sun, rain + Y) − （次の日がもともと雨なら X）
新しい rain = max(sun, rain) − （次の日がもともと晴れなら X）
```

## 小さい例で確認

入力
```text
1
3
SSS
4 1 2
3 5
```

出力
```text
4
```

2 日目だけを雨に変えます。−1 + 5 = 4 です。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    p = 1
    out = []
    for _ in range(int(data[0])):
        N = int(data[p])
        S = data[p + 1]
        X = list(map(int, data[p + 2:p + 2 + N]))
        Y = [0] + list(map(int, data[p + 2 + N:p + 1 + 2 * N]))
        p += 1 + 2 * N
        sun = rain = 0
        for i in range(N):
            sun, rain = max(sun, rain + Y[i]), max(sun, rain)
            if S[i] == "S":
                rain -= X[i]
            else:
                sun -= X[i]
        out.append(max(sun, rain))
    print("\n".join(map(str, out)))


main()
```

計算量：O(N)

## 間違えやすいところ

- 1日目の前には何もないので、最初の Y は 0 とします。

## 覚えておきたいこと

隣同士だけが関係する最適化は、**最後の状態だけを覚える DP**。
